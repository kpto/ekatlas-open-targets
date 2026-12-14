"""Simulation of OT's disease cross-reference coalescing (study scratch).

Reproduces the reference pipeline's xref pass over the pinned EFO-OTAR-slim
graph, staged so each guard's effect can be counted. Used to verify the
ekatlas declarations before the build runs; not part of the graph.
"""
import duckdb

J = "'/home/paul/data/otp-26.12/input/disease/efo_otar_slim.json'"
OPT = "maximum_object_size=250000000"

HEAD = f"""
WITH RECURSIVE t AS (SELECT unnest(graphs[1].nodes) AS n FROM read_json_auto({J}, {OPT})),
edges AS (SELECT unnest(graphs[1].edges) AS ed FROM read_json_auto({J}, {OPT})),
labelled AS (
  SELECT regexp_extract(n.id, '[^/]+$') AS curie, n.id AS url, n.lbl AS lbl,
         CASE lower(split_part(regexp_extract(n.id,'[^/]+$'),'_',1))
           WHEN 'mondo' THEN 1 WHEN 'efo' THEN 2 WHEN 'oba' THEN 3
           WHEN 'orphanet' THEN 4 WHEN 'hp' THEN 100 ELSE 99 END AS prio,
         n AS node
  FROM t WHERE n.type='CLASS' AND NOT coalesce(n.meta.deprecated,false)
),
lab_ranked AS (
  SELECT curie, row_number() OVER (PARTITION BY lower(lbl) ORDER BY prio, curie) AS rn,
         count(*) OVER (PARTITION BY lower(lbl)) AS gs
  FROM labelled
),
active AS (SELECT l.* FROM labelled l JOIN lab_ranked r ON l.curie=r.curie WHERE r.gs=1 OR r.rn=1),
label_superseded AS (
  SELECT r.curie FROM lab_ranked r WHERE r.gs > 1 AND r.rn > 1
),
xraw AS (SELECT a.curie, x.val AS v FROM active a, unnest(a.node.meta.xrefs) AS x
         WHERE x.val IS NOT NULL AND x.val LIKE '%:%'),
xn AS (
  SELECT curie,
    CASE trim(upper(split_part(v,':',1)))
      WHEN 'SCTID' THEN 'SNOMED' WHEN 'SNOMEDCT' THEN 'SNOMED' WHEN 'SNOMEDCT_US' THEN 'SNOMED'
      WHEN 'MSH' THEN 'MESH' WHEN 'ICD10CM' THEN 'ICD10' WHEN 'ICD10WHO' THEN 'ICD10'
      WHEN 'ICD11.FOUNDATION' THEN 'ICD11' WHEN 'ORPHA' THEN 'ORPHANET'
      ELSE trim(upper(split_part(v,':',1))) END AS ns,
    trim(split_part(v,':',-1)) AS code
  FROM xraw
),
xf AS (
  SELECT DISTINCT curie, ns,
    CASE WHEN ns='ORPHANET' THEN 'Orphanet_'||code ELSE ns||'_'||code END AS target,
    ns||':'||code AS canonical
  FROM xn WHERE code <> ''
    AND ns NOT IN ('PMID','UNIPROT','HTTP','HTTPS','WIKIPEDIA','HGNC','HMDB','KEGG','KEGG COMPOUND','METACYC','REACTOME','GTR','CSP')
    AND ns NOT IN ('ICD9','ICD10','ICD11','MEDDRA','FYLER')
),
arm1 AS (
  SELECT DISTINCT a.curie AS t1, b.curie AS t2
  FROM xf a JOIN active b ON a.target = b.curie
  WHERE a.ns IN ('MONDO','EFO','HP','ORPHANET','OBA','DOID','NCIT','GO','MP')
    AND split_part(a.curie,'_',1) <> split_part(b.curie,'_',1)
),
fine AS (SELECT * FROM xf WHERE ns IN ('OMIM','UMLS','SNOMED','MESH','MEDGEN','DOID','NCIT','ORPHANET','MONDO','EFO','HP','GARD','NANDO','NORD','ICDO','ONCOTREE')),
gsizes AS (SELECT canonical, count(*) AS fo FROM fine GROUP BY canonical),
pairs2 AS (
  SELECT DISTINCT f1.curie AS t1, f2.curie AS t2
  FROM fine f1 JOIN fine f2 ON f1.canonical=f2.canonical AND f1.curie < f2.curie
  JOIN gsizes g ON f1.canonical = g.canonical
  WHERE g.fo BETWEEN 2 AND 40
    AND split_part(f1.curie,'_',1) <> split_part(f2.curie,'_',1)
),
names AS (
  SELECT curie, lower(replace(lbl, chr(10), '')) AS nm FROM active
  UNION
  SELECT a.curie, lower(replace(s.val, chr(10), ''))
  FROM active a, unnest(a.node.meta.synonyms) AS s
  WHERE s.pred='hasExactSynonym' AND s.val IS NOT NULL
),
named_raw AS (
  SELECT DISTINCT p.t1, p.t2 FROM pairs2 p
  JOIN names n1 ON p.t1=n1.curie JOIN names n2 ON p.t2=n2.curie AND n1.nm=n2.nm
),
"""

# Ancestor closure over is_a edges, remapped through the label pass.
# Edge endpoints are URLs; superseded URLs map to the label survivor's URL.
ANCESTORS = """
edge_map AS (
  SELECT
    COALESCE(ls.url, e.ed.sub) AS sub,
    COALESCE(lo.url, e.ed.obj) AS obj
  FROM edges e
  LEFT JOIN labelled ls ON ls.url = e.ed.sub
  LEFT JOIN labelled lo ON lo.url = e.ed.obj
  WHERE e.ed.pred = 'is_a'
),
remapped AS (
  SELECT DISTINCT
    COALESCE(surv_s.survivor_url, em.sub) AS sub,
    COALESCE(surv_o.survivor_url, em.obj) AS obj
  FROM edge_map em
  LEFT JOIN (SELECT ls.url, lr.curie AS loser FROM label_superseded_curie lr JOIN labelled ls ON ls.curie = lr.curie) x ON FALSE
  LEFT JOIN label_survivor_map surv_s ON surv_s.loser_url = em.sub
  LEFT JOIN label_survivor_map surv_o ON surv_o.loser_url = em.obj
),
"""

# simpler: label survivor map built directly
SURVMAP = """
label_survivor_map AS (
  SELECT l.url AS loser_url, w.url AS survivor_url
  FROM lab_ranked r
  JOIN labelled l ON l.curie = r.curie
  JOIN labelled w ON w.curie = (
    SELECT r2.curie FROM lab_ranked r2
    WHERE r2.gs = r.gs AND lower(r2.lbl) = (SELECT lower(l3.lbl) FROM labelled l3 WHERE l3.curie = r.curie)
    ORDER BY r2.prio, r2.curie LIMIT 1
  )
  WHERE r.gs > 1 AND r.rn > 1
),
"""

def run(tail: str) -> list:
    sql = HEAD + SURVMAP + ANCESTORS.split("LEFT JOIN (SELECT ls.url")[0] + """
  FROM edge_map em
  LEFT JOIN label_survivor_map surv_s ON surv_s.loser_url = em.sub
  LEFT JOIN label_survivor_map surv_o ON surv_o.loser_url = em.obj
),
anc AS (
  SELECT sub AS term, obj AS ancestor FROM remapped
  UNION
  SELECT a.term, r.obj FROM anc a JOIN remapped r ON a.ancestor = r.sub
),
meas_terms AS (
  SELECT DISTINCT term FROM anc WHERE ancestor = 'EFO_0001444'
  UNION
  SELECT 'EFO_0001444'
),
""" + tail
    return duckdb.sql(sql).fetchall()

# Stage counts: candidate pairs after each guard.
stages = run("""
pairs_sym AS (SELECT t1, t2 FROM named_raw UNION SELECT t2, t1 FROM named_raw),
guarded AS (
  SELECT p.t1, p.t2 FROM pairs_sym p
  WHERE NOT EXISTS (SELECT 1 FROM anc a WHERE a.term = p.t1 AND a.ancestor = p.t2)
    AND NOT EXISTS (SELECT 1 FROM anc a WHERE a.term = p.t2 AND a.ancestor = p.t1)
),
not_mixed AS (
  SELECT g.t1, g.t2 FROM guarded g
  WHERE (g.t1 IN (SELECT term FROM meas_terms)) = (g.t2 IN (SELECT term FROM meas_terms))
)
SELECT
  (SELECT count(*) FROM named_raw),
  (SELECT count(*) FROM guarded),
  (SELECT count(*) FROM not_mixed)
""")
print('named_raw, ancestor-guarded, measurement-guarded:', stages)