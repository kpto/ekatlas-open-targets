"""Diagnose the 11 published disease terms the guard-free xref pass swallows."""
import duckdb

from xref_emitter_test import EMITTER, INPUT, PUB

wrapped = (
    '(SELECT struct_pack(term := term, url := url, label := label, '
    'superseded := superseded, superseded_by := superseded_by) AS "left", '
    'struct_pack(meta := struct_pack(xrefs := xrefs, '
    'synonyms := synonyms)) AS "right" FROM ' + INPUT + ')'
)
sql = EMITTER.format(input=wrapped)

# The 11: published terms my verdict supersedes, with the survivor that took them.
missing = duckdb.sql(f"""
    SELECT v.term, v.superseded_by, v.label
    FROM ({sql}) v
    JOIN read_parquet({PUB}) p ON p.id = v.term
    WHERE v.superseded
""").fetchall()
print(f"published terms swallowed ({len(missing)}):")
for row in missing:
    print(" ", row)

# Ancestor check: is each swallowed term an is_a ancestor/descendant of its
# survivor (direct or transitive), over the source edges?
J = "'/home/paul/data/otp-26.12/input/disease/efo_otar_slim.json'"
anc_sql = f"""
WITH RECURSIVE e AS (
    SELECT unnest(graphs[1].edges) AS ed
    FROM read_json_auto({J}, maximum_object_size=250000000)
),
edges AS (
    SELECT regexp_extract(ed.sub, '[^/]+$') AS sub,
           regexp_extract(ed.obj, '[^/]+$') AS obj
    FROM e
    WHERE ed.pred = 'is_a'
),
anc AS (SELECT sub AS term, obj AS ancestor FROM edges
        UNION SELECT a.term, e2.obj FROM anc a JOIN edges e2 ON a.ancestor = e2.sub)
SELECT term, ancestor FROM anc
"""
anc = {(r[0], r[1]) for r in duckdb.sql(anc_sql).fetchall()}
pairs = [(t, s) for t, s, _ in missing]
print("\nancestor-protected pairs (one is an ancestor of the other):")
for t, s in pairs:
    if (t, s) in anc or (s, t) in anc:
        print(" ", t, "<->", s)
print("\nnot ancestor-related:")
for t, s in pairs:
    if (t, s) not in anc and (s, t) not in anc:
        print(" ", t, "<->", s)