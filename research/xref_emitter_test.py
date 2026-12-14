"""Emitter-SQL test for cross-reference coalescing (study scratch).

Runs the relation operation's SQL over a simulated join input (label-resolved
terms with their source-node annotations) and compares the resulting namespace
against the published disease CURIE set. When it matches, the SQL goes into
the emitter verbatim.
"""
import duckdb

J = "'/home/paul/data/otp-26.12/input/disease/efo_otar_slim.json'"
OPT = "maximum_object_size=250000000"
PUB = "'/home/paul/data/otp-26.12/output/disease/00000000.parquet'"

# The simulated input view: one row per label-resolved term with its node's
# annotations — what the join row source materialises at runtime.
INPUT = f"""(
  WITH t AS (SELECT unnest(graphs[1].nodes) AS n FROM read_json_auto({J}, {OPT})),
  labelled AS (
    SELECT regexp_extract(n.id, '[^/]+$') AS curie, n.id AS url, n.lbl AS lbl,
           CASE lower(split_part(regexp_extract(n.id,'[^/]+$'),'_',1))
             WHEN 'mondo' THEN 1 WHEN 'efo' THEN 2 WHEN 'oba' THEN 3
             WHEN 'orphanet' THEN 4 WHEN 'hp' THEN 100 ELSE 99 END AS prio,
           n AS node
    FROM t WHERE n.type='CLASS' AND NOT coalesce(n.meta.deprecated,false)
  ),
  ranked AS (
    SELECT curie, url, lbl, node,
           row_number() OVER (PARTITION BY lower(lbl) ORDER BY prio, curie) AS rn,
           count(*) OVER (PARTITION BY lower(lbl)) AS gs
    FROM labelled
  ),
  winners AS (
    SELECT lower(lbl) AS lbl_key, curie AS winner_curie
    FROM ranked WHERE rn = 1
  )
  SELECT r.curie AS term, r.url, r.lbl AS label,
         (r.gs > 1 AND r.rn > 1) AS superseded,
         CASE WHEN r.gs > 1 AND r.rn > 1 THEN w.winner_curie END AS superseded_by,
         r.node.meta.xrefs AS xrefs,
         r.node.meta.synonyms AS synonyms
  FROM ranked r LEFT JOIN winners w ON lower(r.lbl) = w.lbl_key
)"""

EMITTER = """
WITH RECURSIVE rows AS (
    SELECT "left".term AS term, "left".url AS url, "left".label AS label,
           "left".superseded AS label_superseded,
           "left".superseded_by AS label_survivor,
           "right".meta.xrefs AS xrefs,
           "right".meta.synonyms AS synonyms
    FROM {input}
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
),
verdict AS (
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
)
SELECT term, url, label, superseded, superseded_by FROM verdict
"""


def main() -> None:
    # The runtime join view materialises on/left/right struct columns; wrap
    # the flat simulation into the same shape so the emitter SQL is exercised
    # exactly as it will run.
    wrapped = (
        "(SELECT "
        "struct_pack(term := term, url := url, label := label, "
        "superseded := superseded, superseded_by := superseded_by) AS \"left\", "
        "struct_pack(meta := struct_pack(xrefs := xrefs, "
        "synonyms := synonyms)) AS \"right\" "
        f"FROM {INPUT})"
    )
    sql = EMITTER.format(input=wrapped)
    verdict = duckdb.sql(sql)
    print("verdict rows:", verdict.__class__ and verdict.fetchall().__len__())
    ns = duckdb.sql(f"""
        SELECT term FROM ({sql}) v WHERE NOT superseded
    """)
    mine = {r[0] for r in ns.fetchall()}
    pub = {r[0] for r in duckdb.sql(
        f"SELECT DISTINCT id FROM read_parquet({PUB})").fetchall()}
    print("mine:", len(mine), "published:", len(pub))
    print("published not in mine:", len(pub - mine), sorted(pub - mine)[:5])
    print("mine not published:", len(mine - pub), sorted(mine - pub)[:5])


if __name__ == "__main__":
    main()