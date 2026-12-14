"""Grounding measurements for the association-scoring slice.

Reads the release mirror (source/) and reproduces, outside the graph, the
identity resolution and score policies the slice will declare, so the report
can state measured coverage. Not part of the build.
"""

from __future__ import annotations

import collections
import csv
import json
import math
import re
import sys

import duckdb

SRC = "../source"

con = duckdb.connect()

# ---------------------------------------------------------------- namespace
# Reproduce the disease-namespace chain with the project's own emitter SQL:
# live terms -> supersede_label_collisions -> coalesce_by_cross_reference.
sys.path.insert(0, "../graph")
from project.modules.coalesce_by_cross_reference import (  # noqa: E402
    CoalesceByCrossReferenceEmitter,
)
from project.modules.supersede_label_collisions import (  # noqa: E402
    SupersedeLabelCollisionsEmitter,
)

print("loading efo_otar_slim.json ...")
with open(f"{SRC}/input/disease/efo_otar_slim.json") as fh:
    nodes = json.load(fh)["graphs"][0]["nodes"]
print("nodes:", len(nodes))

rows = []
for n in nodes:
    meta = n.get("meta") or {}
    xrefs = json.dumps([{"val": x.get("val")} for x in (meta.get("xrefs") or [])])
    synonyms = json.dumps(
        [{"pred": s.get("pred"), "val": s.get("val")}
         for s in (meta.get("synonyms") or [])]
    )
    rows.append((
        n.get("id"), n.get("lbl"), n.get("type"),
        bool((meta.get("deprecated") or False)),
        xrefs, synonyms,
    ))

con.execute("CREATE TABLE nodes(id VARCHAR, lbl VARCHAR, type VARCHAR, "
            "deprecated BOOLEAN, xrefs VARCHAR, synonyms VARCHAR)")
con.executemany("INSERT INTO nodes VALUES (?,?,?,?,?,?)", rows)
del rows, nodes

con.sql("""
CREATE TABLE live AS
SELECT regexp_extract(id, '[^/]+$') AS term, id AS url, lbl AS label
FROM nodes
WHERE type = 'CLASS' AND NOT deprecated
""")
print("live terms:", con.sql("SELECT count(*) FROM live").fetchall()[0])

sup = SupersedeLabelCollisionsEmitter()
label_sql = sup.emit.__wrapped__ if hasattr(sup.emit, "__wrapped__") else None
# call the emitter's SQL body directly with a stand-in plan/context
class _Plan:
    input = None
class _Ctx:
    def relation_for(self, _plan):
        return "live"
label_resolved_sql = SupersedeLabelCollisionsEmitter().emit(_Plan(), _Ctx())
con.sql(f"CREATE TABLE label_resolved AS {label_resolved_sql}")
print("label-resolved:", con.sql("SELECT count(*), count(*) FILTER (superseded) FROM label_resolved").fetchall()[0])

# coalesce: input shape is left(label-resolved) joined right(nodes) on url=id
class _Plan2:
    input = None
class _Ctx2:
    def relation_for(self, _plan):
        return (
            "(SELECT l.term AS term, l.url AS url, l.label AS label, "
            "l.superseded AS superseded, l.superseded_by AS superseded_by, "
            "from_json(n.xrefs, '[\"STRUCT(val VARCHAR)\"]')::STRUCT(val VARCHAR)[] AS xrefs, "
            "from_json(n.synonyms, '[\"STRUCT(pred VARCHAR, val VARCHAR)\"]')::STRUCT(pred VARCHAR, val VARCHAR)[] AS synonyms "
            "FROM label_resolved l JOIN nodes n ON l.url = n.id)"
        )

xref_emitter_sql = CoalesceByCrossReferenceEmitter().emit(_Plan2(), _Ctx2())
# the emitter's `rows` CTE reads "left".x and "right".meta.x from the joined
# row source; this stand-in relation already names the members, so rewrite the
# CTE's select list to read them directly.
xref_emitter_sql = re.sub(
    r'SELECT "left"\.term AS term.*?AS synonyms',
    "SELECT term, url, label, superseded AS label_superseded, "
    "superseded_by AS label_survivor, xrefs, synonyms",
    xref_emitter_sql,
    count=1,
    flags=re.S,
)
assert '"left"' not in xref_emitter_sql, "rows CTE rewrite missed"
con.sql(f"CREATE TABLE xref_resolved AS {xref_emitter_sql}")
con.sql("CREATE TABLE coalesced AS SELECT term, label FROM xref_resolved WHERE NOT superseded")
print("xref-resolved:", con.sql("SELECT count(*), count(*) FILTER (superseded) FROM xref_resolved").fetchall()[0])
print("coalesced terms:", con.sql("SELECT count(*) FROM coalesced").fetchall()[0])

coalesced = {r[0]: r[1] for r in con.sql("SELECT term, label FROM coalesced").fetchall()}
labels = collections.defaultdict(set)
for term, label in coalesced.items():
    labels[label].add(term)
print("coalesced label collisions:", sum(1 for v in labels.values() if len(v) > 1))

# ------------------------------------------------------------- gene universe
con.sql(f"""
CREATE TABLE seq_region AS
SELECT * FROM read_csv('{SRC}/input/ensembl/homo_sapiens/seq_region.txt.gz',
    delim='\t', header=false, nullstr='\\N',
    columns={{seq_region_id: 'BIGINT', name: 'VARCHAR', coord_system_id: 'BIGINT', length: 'BIGINT'}})
""")
con.sql(f"""
CREATE TABLE genes AS
SELECT * FROM read_csv('{SRC}/input/ensembl/homo_sapiens/gene.txt.gz',
    delim='\t', header=false, nullstr='\\N',
    columns={{gene_id: 'BIGINT', biotype: 'VARCHAR', analysis_id: 'BIGINT',
             seq_region_id: 'BIGINT', seq_region_start: 'BIGINT', seq_region_end: 'BIGINT',
             seq_region_strand: 'BIGINT', display_xref_id: 'BIGINT', source: 'VARCHAR',
             description: 'VARCHAR', is_current: 'BIGINT', canonical_transcript_id: 'BIGINT',
             stable_id: 'VARCHAR', version: 'BIGINT', created_date: 'VARCHAR',
             modified_date: 'VARCHAR'}})
""")
canon = con.sql("""
SELECT count(*) FROM genes g JOIN seq_region r ON g.seq_region_id = r.seq_region_id
WHERE r.name IN ('1','2','3','4','5','6','7','8','9','10','11','12','13','14','15',
                 '16','17','18','19','20','21','22','X','Y','MT')
""").fetchall()[0]
print("genes total:", con.sql("SELECT count(*) FROM genes").fetchall()[0],
      "| canonical-chromosome genes:", canon)
canonical_genes = {r[0] for r in con.sql("""
SELECT g.stable_id FROM genes g JOIN seq_region r ON g.seq_region_id = r.seq_region_id
WHERE r.name IN ('1','2','3','4','5','6','7','8','9','10','11','12','13','14','15',
                 '16','17','18','19','20','21','22','X','Y','MT')
""").fetchall()}

# ------------------------------------------------------------------- HGNC
hgnc_docs = json.load(open(f"{SRC}/input/target/genenames/hgnc_complete_set.json"))["response"]["docs"]
sym2ensg = {}
for d in hgnc_docs:
    sym = d.get("symbol")
    if sym:
        sym2ensg[sym] = d.get("ensembl_gene_id")
print("HGNC docs:", len(hgnc_docs), "| symbols:", len(sym2ensg),
      "| without ensembl id:", sum(1 for v in sym2ensg.values() if not v))

# -------------------------------------------------------------- cancer2EFO
con.sql(f"""
CREATE TABLE c2e AS
SELECT * FROM read_csv('{SRC}/input/ot_curation/mappings/disease/cancer2EFO_mappings.tsv',
    delim='\t', header=true)
""")
print("cancer2EFO rows:", con.sql("SELECT count(*) FROM c2e").fetchall()[0],
      "| distinct acronyms:", con.sql("SELECT count(DISTINCT Cancer_type_acronym) FROM c2e").fetchall()[0],
      "| acronyms with >1 id:", con.sql(
          "SELECT count(*) FROM (SELECT Cancer_type_acronym FROM c2e GROUP BY 1 HAVING count(DISTINCT EFO_id) > 1)").fetchall()[0])
acr2id = dict(con.sql("SELECT DISTINCT Cancer_type_acronym, trim(EFO_id) FROM c2e").fetchall())

# ------------------------------------------------------------------ scores
def log10_rescaled(value: float, out_min: float, weak_ref: float, strong_ref: float):
    if value is None or math.isnan(value):
        return None
    if value <= 0:
        return 1.0
    log_weak, log_strong = math.log10(weak_ref), math.log10(strong_ref)
    rescaled = (1.0 - out_min) * (math.log10(value) - log_weak) / (log_strong - log_weak) + out_min
    return min(1.0, max(out_min, rescaled))

MAX_HARMONIC_SUM = sum(1.0 / (i * i) for i in range(1, 1001))
print(f"MAX_HARMONIC_SUM = {MAX_HARMONIC_SUM!r}")

CONFIDENCE_SCORES = {
    "definitive": 1.0, "both RD and IF": 1.0, "strong": 1.0,
    "moderate": 0.5, "limited": 0.01,
}

# ----------------------------------------------------------- IntOGen evidence
intogen = list(csv.DictReader(
    open(f"{SRC}/input/evidence/intogen/Compendium_Cancer_Genes.tsv"), delimiter="\t"))
print("\n== IntOGen ==", len(intogen), "rows")
res_sym = res_dis = res_both = 0
scored = []
unres_sym = collections.Counter()
unres_dis = collections.Counter()
for r in intogen:
    ens = sym2ensg.get(r["SYMBOL"])
    curie = acr2id.get(r["CANCER_TYPE"])
    s = res_sym_ = bool(ens)
    d = bool(curie)
    if s:
        res_sym += 1
    else:
        unres_sym[r["SYMBOL"]] += 1
    if d:
        res_dis += 1
    else:
        unres_dis[r["CANCER_TYPE"]] += 1
    q = float(r["QVALUE_COMBINATION"])
    score = log10_rescaled(q, 0.25, 0.1, 1e-10)
    if s and d and score is not None and score > 0:
        scored.append((ens, curie, score))
        res_both += 1
print("symbol resolves:", res_sym, "| cancer type maps:", res_dis,
      "| both (scored rows):", res_both)
print("unresolved symbols:", dict(unres_sym))
print("unmapped acronyms:", len(unres_dis), "acronyms,", sum(unres_dis.values()), "rows")
ensg_in_universe = sum(1 for ens, _, _ in scored if ens in canonical_genes)
curie_in_namespace = sum(1 for _, curie, _ in scored if curie in coalesced)
both_in = sum(1 for ens, curie, _ in scored
              if ens in canonical_genes and curie in coalesced)
print("of scored rows: ENSG in canonical universe:", ensg_in_universe,
      "| CURIE in coalesced namespace:", curie_in_namespace, "| both:", both_in)
intogen_pairs = {(e, c) for e, c, _ in scored
                 if e in canonical_genes and c in coalesced}
print("IntOGen distinct pairs (both endpoints in universe):", len(intogen_pairs))
print("IntOGen distinct targets:", len({e for e, _ in intogen_pairs}),
      "| distinct diseases:", len({c for _, c in intogen_pairs}))

# ------------------------------------------------------ Gene2Phenotype panels
con.sql(f"""
CREATE TABLE g2p AS
SELECT * FROM read_csv([
  '{SRC}/input/evidence/gene2phenotype/cancer.csv',
  '{SRC}/input/evidence/gene2phenotype/cardiac.csv',
  '{SRC}/input/evidence/gene2phenotype/dd.csv',
  '{SRC}/input/evidence/gene2phenotype/ear.csv',
  '{SRC}/input/evidence/gene2phenotype/eye.csv',
  '{SRC}/input/evidence/gene2phenotype/skeletal.csv',
  '{SRC}/input/evidence/gene2phenotype/skin.csv'],
  header=true, all_varchar=true, strict_mode=false)
""")
print("\n== Gene2Phenotype ==", con.sql("SELECT count(*) FROM g2p").fetchall()[0],
      "panel rows,", con.sql('SELECT count(DISTINCT "g2p id") FROM g2p').fetchall()[0],
      "distinct entries")

# ontoma lookups
con.sql(f"""
CREATE TABLE id_lut AS
SELECT entityLabelNormalised AS k,
       list(e.entityId) AS ids,
       list(e.entitySource) AS sources
FROM read_parquet('{SRC}/intermediate/ontoma/disease_id_lookup_table.parquet'),
     unnest(entityIds) AS t(e)
WHERE entityKind = 'id' AND entityType = 'DS'
GROUP BY 1
""")
con.sql(f"""
CREATE TABLE label_lut AS
SELECT entityLabelNormalised AS k,
       list(e.entityId) AS ids
FROM read_parquet('{SRC}/intermediate/ontoma/disease_label_lookup_table.parquet'),
     unnest(entityIds) AS t(e)
WHERE entityKind = 'label' AND entityType = 'DS'
GROUP BY 1
""")
print("id_lut keys:", con.sql("SELECT count(*) FROM id_lut").fetchall()[0],
      "| label_lut keys:", con.sql("SELECT count(*) FROM label_lut").fetchall()[0])
id_lut = {k: ids for k, ids in con.sql("SELECT k, ids FROM id_lut").fetchall()}
label_lut = {k: ids for k, ids in con.sql("SELECT k, ids FROM label_lut").fetchall()}

RELATED_PREFIX = re.compile(r"[^\n\r\u0085\u2028\u2029]+-related ")

def symbol_normalise(label: str) -> str:
    return re.sub(r"[^A-Za-z0-9_]", "", label).lower()

entries = {}
for r in con.sql(
        'SELECT "g2p id", "gene symbol", "disease name", "disease mim", '
        '"disease MONDO", confidence FROM g2p').fetchall():
    gid, sym, name, mim, mondo, conf = r
    entries.setdefault(gid, (sym, name, mim, mondo, conf))
print("distinct entries:", len(entries))

RELATED_PREFIX_STRIP = re.compile(r"^[^\n\r\u0085\u2028\u2029]+-related ")

g2p_scored = []
id_route_hits = label_route_hits = 0
id_route_miss = label_route_miss = 0
lut_label_hits = 0
multi_id = 0
for gid, (sym, name, mim, mondo, conf) in entries.items():
    score = CONFIDENCE_SCORES.get(conf) if conf else None
    if score is None or score <= 0:
        continue  # disputed/refuted/unknown confidence: no score, not support
    ens = sym2ensg.get(sym) if sym else None
    if not ens:
        continue
    curies = set()
    stated_id = None
    if mondo:
        stated_id = mondo
    elif mim and not str(mim).startswith("No disease mim"):
        stated_id = f"OMIM:{mim}"
    if stated_id:
        ids = id_lut.get(symbol_normalise(stated_id))
        if ids:
            id_route_hits += 1
            if len(set(ids)) > 1:
                multi_id += 1
            curies.update(ids)
        else:
            id_route_miss += 1
    # label route: stripped label, exact match against coalesced namespace labels
    stripped = RELATED_PREFIX_STRIP.sub("", name or "")
    if stripped:
        hit = labels.get(stripped)
        if hit:
            label_route_hits += 1
            curies.update(hit)
        else:
            label_route_miss += 1
    # ontoma label LUT with symbol-track normalisation (measurement only)
    if name:
        if symbol_normalise(name) in label_lut:
            lut_label_hits += 1
    for c in curies:
        if c in coalesced and ens in canonical_genes:
            g2p_scored.append((ens, c, score))

print("entries with score>0:", sum(1 for gid, (sym, name, mim, mondo, conf) in entries.items()
                                   if (CONFIDENCE_SCORES.get(conf) or 0) > 0))
print("id route hits:", id_route_hits, "| misses:", id_route_miss,
      "| hits with >1 CURIE:", multi_id)
print("label route (namespace exact) hits:", label_route_hits, "| misses:", label_route_miss)
print("ontoma label LUT hits (symbol-track normalisation):", lut_label_hits)
g2p_ensg_ok = sum(1 for gid, (sym, *_rest) in entries.items() if sym2ensg.get(sym))
print("entries whose gene symbol resolves via HGNC:", g2p_ensg_ok)
g2p_pairs = {(e, c) for e, c, _ in g2p_scored}
print("g2p scored rows (exploded):", len(g2p_scored),
      "| distinct pairs:", len(g2p_pairs),
      "| distinct targets:", len({e for e, _ in g2p_pairs}),
      "| distinct diseases:", len({c for _, c in g2p_pairs}))

# ------------------------------------------------------------------ combine
union_pairs = intogen_pairs | g2p_pairs
print("\n== union ==")
print("distinct pairs (union of both sources):", len(union_pairs))
print("pairs in both sources:", len(intogen_pairs & g2p_pairs))

aod = con.sql(f"""
SELECT count(*) FROM read_parquet('{SRC}/output/association_overall_direct/*.parquet')
""").fetchall()[0]
print("published association_overall_direct rows (reference):", aod)
