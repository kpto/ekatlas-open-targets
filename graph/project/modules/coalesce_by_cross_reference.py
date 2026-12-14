"""Coalesce active terms the ontologies equate by cross-reference.

Two arms propose equivalence between terms of different ontologies. The first
arm trusts a curator's assertion: a term whose cross-reference names another
term's ontology identifier is that term. The second arm requires corroboration:
terms sharing a fine-grained cross-reference (a vocabulary whose codes denote a
single clinical concept) AND an exact name are the same term, unless a shared
code is a hub carried by more than forty terms, or the group bridges two terms
of one ontology. Namespaces that assert no identity (publications, proteins,
links) and coarse classification codes (many-to-one by design) never propose
equivalence; spellings the ontologies disagree on (SCTID/SNOMEDCT_US/SNOMED)
are folded first. Only the merge prefixes efo, mondo, hp, orphanet and oba take
part: a biological process or a mouse phenotype is not a disease duplicate.

The operation annotates every input row with the resolution's verdict. It does
not apply the reference implementation's hierarchy guards (the subclass-
ancestor and measurement-branch separations): they read the graph of links,
which is outside this operation's field of view. The relation that publishes
this operation's result states that shortfall.
"""

from collections.abc import Sequence

from ekatlas import (
    Nullable,
    RelationOperation,
    RelationOperationSpec,
    Selection,
    Shape,
)
from ekatlas.distribution.languages.data.model.internal.dto import (
    RowOperationDTO,
)
from ekatlas.distribution.modules.duckdb import (
    RowSourceEmissionContext,
)


class CrossReferenceResolution(Shape):
    term: Selection[str]
    url: Selection[str]
    label: Selection[str]
    superseded: Selection[bool]
    superseded_by: Selection[Nullable[str]]


COALESCE_BY_XREF = RelationOperationSpec(
    name="coalesce_by_cross_reference",
    output=CrossReferenceResolution,
    grain="one_per_input_row",
)

coalesce_by_cross_reference = RelationOperation(COALESCE_BY_XREF)


class CoalesceByCrossReferenceEmitter:
    """Emit the per-term cross-reference verdict over the input rows."""

    node_type = RowOperationDTO

    def emit(
        self, plan: RowOperationDTO, context: RowSourceEmissionContext,
    ) -> str:
        relation = context.relation_for(plan.input)
        return f"""
WITH RECURSIVE rows AS (
    SELECT "left".term AS term, "left".url AS url, "left".label AS label,
           "left".superseded AS label_superseded,
           "left".superseded_by AS label_survivor,
           "right".meta.xrefs AS xrefs,
           "right".meta.synonyms AS synonyms
    FROM {relation}
),
active AS (
    SELECT * FROM rows
    WHERE NOT label_superseded
      AND lower(split_part(term, '_', 1)) IN
          ('efo', 'mondo', 'hp', 'orphanet', 'oba')
),
xraw AS (
    SELECT term, x.val AS v
    FROM active, unnest(xrefs) AS x
    WHERE x.val IS NOT NULL AND x.val LIKE '%:%'
),
xn AS (
    SELECT term,
        CASE trim(upper(split_part(v, ':', 1)))
            WHEN 'SCTID' THEN 'SNOMED' WHEN 'SNOMEDCT' THEN 'SNOMED'
            WHEN 'SNOMEDCT_US' THEN 'SNOMED' WHEN 'MSH' THEN 'MESH'
            WHEN 'ICD10CM' THEN 'ICD10' WHEN 'ICD10WHO' THEN 'ICD10'
            WHEN 'ICD11.FOUNDATION' THEN 'ICD11' WHEN 'ORPHA' THEN 'ORPHANET'
            ELSE trim(upper(split_part(v, ':', 1)))
        END AS ns,
        trim(split_part(v, ':', -1)) AS code
    FROM xraw
),
xf AS (
    SELECT DISTINCT term, ns,
        CASE WHEN ns = 'ORPHANET' THEN 'Orphanet_' || code
             ELSE ns || '_' || code END AS target,
        ns || ':' || code AS canonical
    FROM xn
    WHERE code <> ''
      AND ns NOT IN ('PMID','UNIPROT','HTTP','HTTPS','WIKIPEDIA','HGNC',
                     'HMDB','KEGG','KEGG COMPOUND','METACYC','REACTOME',
                     'GTR','CSP')
      AND ns NOT IN ('ICD9','ICD10','ICD11','MEDDRA','FYLER')
),
arm1 AS (
    SELECT DISTINCT a.term AS t1, b.term AS t2
    FROM xf a JOIN active b ON a.target = b.term
    WHERE a.ns IN ('MONDO','EFO','HP','ORPHANET','OBA','DOID','NCIT','GO','MP')
      AND split_part(a.term,'_',1) <> split_part(b.term,'_',1)
),
fine AS (
    SELECT * FROM xf
    WHERE ns IN ('OMIM','UMLS','SNOMED','MESH','MEDGEN','DOID','NCIT',
                 'ORPHANET','MONDO','EFO','HP','GARD','NANDO','NORD',
                 'ICDO','ONCOTREE')
),
gsizes AS (SELECT canonical, count(*) AS fo FROM fine GROUP BY canonical),
pairs2 AS (
    SELECT DISTINCT f1.term AS t1, f2.term AS t2
    FROM fine f1 JOIN fine f2
      ON f1.canonical = f2.canonical AND f1.term < f2.term
    JOIN gsizes g ON f1.canonical = g.canonical
    WHERE g.fo BETWEEN 2 AND 40
      AND split_part(f1.term,'_',1) <> split_part(f2.term,'_',1)
),
names AS (
    SELECT term AS curie, lower(replace(label, chr(10), '')) AS nm FROM active
    UNION
    SELECT r.term, lower(replace(s.val, chr(10), ''))
    FROM active r, unnest(r.synonyms) AS s
    WHERE s.pred = 'hasExactSynonym' AND s.val IS NOT NULL
),
named AS (
    SELECT DISTINCT p.t1, p.t2 FROM pairs2 p
    JOIN names n1 ON p.t1 = n1.curie
    JOIN names n2 ON p.t2 = n2.curie AND n1.nm = n2.nm
),
sym AS (
    SELECT t1, t2 FROM arm1 UNION SELECT t2, t1 FROM arm1
    UNION SELECT t1, t2 FROM named UNION SELECT t2, t1 FROM named
),
prop AS (
    SELECT DISTINCT t1 AS term, t1 AS root FROM sym
    UNION
    SELECT s.t2, MIN(p.root)
    FROM sym s JOIN prop p ON s.t1 = p.term
    GROUP BY s.t2
),
comp AS (SELECT term, min(root) AS root FROM prop GROUP BY term),
comp_stat AS (
    SELECT root AS comp, count(DISTINCT split_part(term,'_',1)) AS n_pref,
           count(*) AS n
    FROM comp GROUP BY root
),
valid AS (SELECT comp FROM comp_stat WHERE n_pref = n),
surv AS (
    SELECT c.root AS comp,
           arg_min(c.term, (
               CASE lower(split_part(c.term,'_',1))
                 WHEN 'mondo' THEN 1 WHEN 'efo' THEN 2 WHEN 'oba' THEN 3
                 WHEN 'orphanet' THEN 4 WHEN 'hp' THEN 100 ELSE 99 END,
               c.term)) AS survivor
    FROM comp c JOIN valid v ON c.root = v.comp
    GROUP BY c.root
)
SELECT r.term, r.url, r.label,
    CASE
        WHEN r.label_superseded THEN true
        WHEN c.root IS NOT NULL AND v.comp IS NOT NULL
             AND r.term <> s.survivor THEN true
        ELSE false
    END AS superseded,
    CASE
        WHEN r.label_superseded THEN r.label_survivor
        WHEN c.root IS NOT NULL AND v.comp IS NOT NULL
             AND r.term <> s.survivor THEN s.survivor
    END AS superseded_by
FROM rows r
LEFT JOIN comp c ON r.term = c.term
LEFT JOIN valid v ON c.root = v.comp
LEFT JOIN surv s ON c.root = s.comp
"""


__all__ = [
    "COALESCE_BY_XREF",
    "CoalesceByCrossReferenceEmitter",
    "CrossReferenceResolution",
    "coalesce_by_cross_reference",
]