# Start here: the design record

This file is the model a cold reader reads before the code: the directory briefs
and the declarations assume it. Answers are kept here as the design record of
the Open Targets knowledge graph.

## 1. Why does this graph exist?

- What decision or question should it support? Which molecular targets are
  implicated in which diseases: what evidence and annotation underpin each
  implication, and how does the integrated evidence rank each pair among
  candidate targets? The graph supports systematic identification and
  prioritisation of therapeutic drug targets.
- For whom? Researchers doing target identification and prioritisation in drug
  discovery, and the wider biomedical community that uses the platform's open
  data.
- What is it explicitly not for? It makes no causal, mechanistic or clinical
  claims. An association score ranks target–disease pairs within a release; it
  is not a confidence score, a probability, or an approval. The graph does not
  re-run the upstream computation that produced its pinned source data, and it
  does not replace any evidence source's own caveats.

## 2. What exists?

Record kinds the graph asserts:

- `target` — a gene presented as a drug-target candidate. Identity: Ensembl
  gene identifier. One record means: this gene is in the platform's target
  namespace with its current annotation. A consumer may not infer functional
  importance, druggability, safety or therapeutic benefit from a target record's
  existence.
- `disease` — a disease or phenotype term. Identity: EFO term identifier. One
  record means: this term is in the platform's disease namespace. A consumer may
  not infer clinical granularity beyond the ontology term, nor that related
  terms are interchangeable.
- `association` — the core claim: one target is implicated in one disease.
  Identity: the (disease, target) pair. One record means: the integrated
  evidence supports prioritising this pair at the published score. Claims:
  every association names exactly one target and one disease, and links back to
  the evidence rows it was built from. Limitations: the score is a ranking
  signal within a release, not confidence; absence of an association is not
  evidence of absence.
- Evidence records — one kind per evidence source, added slice by slice. Each
  asserts only what its source supports, with the source's own caveats stated
  as limitations (a ClinGen validity curation is not a causal claim; a CRISPR
  screen result is not a human observation).
- Annotation records (variant, transcript, drug, study, biosample, and the
  ontology tables) — identity anchors and context for the same use.

Reference tables and controlled vocabularies: datasources and datatypes are
reference records with stated meanings — a bare `datasourceId`/`datatypeId`
code on a finding is a shortfall, not a reference. Thresholds (score caps,
normalisation constants, weights) are declared where they are compared, each
with its direction (minimum or maximum) stated.

Two similar kinds that share a use: `direct` and `indirect` associations share
the (target, disease) identity space but carry different epistemic caveats —
direct evidence links target and disease themselves; indirect evidence links
them through shared annotations. They are two fulfilments of the same record
kind, bound separately, never one merged relation: the caveat is part of what
the consumer must be told.

## 3. What supplies them?

Domain relations the graph reads. All are pinned assets under the release
snapshot: `input/` (primary data as fetched from providers) and `intermediate/`
(computed intermediates the consortium's upstream machinery produced and the
graph takes as given). The published release itself is never an input.

- Entity relations: Ensembl gene dumps (`input/ensembl/`), HGNC complete set
  (`input/target/genenames/`), EFO and Mondo ontology dumps (`input/disease/`).
  One row = one gene / one ontology term as the source states it; identity = the
  source's own accession (Ensembl gene ID, EFO/Mondo ID). They do not guarantee
  cross-source consistency, currency, or that a row's labels resolve.
- Evidence relations: one per source (IntOGen compendium, ClinGen curation
  file, Gene2Phenotype panels, EVA, Orphanet, Project Score, CRISPR screens,
  Europe PMC literature, UniProt, Reactome, …), plus validated intermediates
  (`intermediate/validated/`) where the upstream machinery has already produced
  them. One row = one evidence statement as the source states it; identity =
  the source's own row key; they do not guarantee that gene symbols or disease
  labels resolve to platform identities.
- Association relations: derived, not sourced. Evidence rows are resolved to
  platform identities, scored per source, and aggregated into per-datasource,
  per-datatype and overall scores. Each aggregation is an independent domain
  concept with its own limitations and is declared separately.
- Reused relations: the target and disease identity relations are reused by
  every record kind; evidence relations are reused by the scoring relations.
- Private stages: row mechanics under one meaning — e.g. the top-N truncation
  and rank weighting inside one datasource's aggregation — are stages, not
  relations, because no consumer reads them separately.
- Adapters (decode only, preserve grain/identity/absence): Ensembl `.txt.gz`
  dumps with header conventions; the EFO ontology JSON (nested nodes/edges/meta
  — preserved, not flattened); HGNC JSON; semi-structured CSV with preamble
  rows (ClinGen); TSV compendia (IntOGen); gzipped literature extracts.
- Value calculations missing from the shipped set: none foreseen at the first
  slice; the harmonic-sum aggregation changes grain and will be declared as a
  relation operation with a matching `Definition` grain.
- Thresholds and directions: the evidence-score cap is a maximum (the pool is
  truncated from above); `MAX_HARMONIC_SUM` is a normalising constant, not a
  threshold; datasource weights are a policy input whose direction (higher
  weight = stronger datasource) is stated at the relation that applies them.
- What makes a row a valid measurement: an evidence row counts as support when
  the source states both a target identity and a disease identity; a blank
  score is not a zero and is not counted as support. Each evidence relation
  states its own rule at its own grain.
- Semi-structured sources: ClinGen preamble rows, EFO nested metadata, Ensembl
  header conventions, UniProt free-text fields. Decoders preserve what the
  source states, including optional identities; where an identity is positional
  (e.g. a column order), the relation says so.

## 4. How does each relation fulfil each record?

Each binding names the record's use, then how the relation answers it — grain,
identity, coverage — and where it falls short. At declaration time:

- `association` ← the overall aggregation of direct evidence: grain
  (target, disease) within a release; identity the pair of platform
  identifiers; coverage limited to pairs with at least one scored evidence row.
  Shortfall: the relation cannot say why a pair is absent — absence carries no
  statement.
- `target` / `disease` ← the entity relations: grain one gene / one term;
  identity the source accession; coverage the pinned Ensembl/EFO snapshot.
  Shortfall: names and synonyms are display, not identity, and a record's
  annotation is only as current as the pinned snapshot.

Further bindings are stated in their own files as each slice is declared.

## 5. What is the first slice?

The first slice made one real question explainable end to end:
*"Which targets does the platform associate with a given disease, and what
does one such association assert?"*

- Declared as: the graph declaration with its root purpose; the `target` and
  `disease` identity records; and the `associated_with` edge as the
  association record — its direct fulfilment scored end to end from the
  IntOGen and Gene2Phenotype streams (the smallest complete streams the
  contract research supported: evidence rows resolved to platform identities
  through HGNC and the ontoma lookups, scored per source under declared
  policies, aggregated by harmonic sum), and its indirect fulfilment by
  declared upward is_a propagation through the disease hierarchy. The two
  fulfilments are bound separately and never merged; the caveat is part of
  what the consumer is told.
- Every scoring policy constant is declared with its direction (the top-50
  cap as a maximum, rank-squared weighting, the MAX_HARMONIC_SUM
  normaliser, per-source score mappings, datasource weights), and the
  coverage shortfalls are stated in the bindings: two of the release's ~20
  datasources, no datatype partition (neither source states one), no
  novelty/timeseries (the scored evidence carries no dates), and the
  reference's hierarchy guards outside the resolution's field of view.
- The rest of the release's range was added slice by slice, each with its
  meanings declared before its rows: entity namespaces (variant, transcript,
  drug, biosample, sequence-ontology terms, homology, mouse phenotype), the
  evidence streams whose pinned assets decode (EVA, UniProt variants,
  PanelApp, Project Score, cancer biomarkers and census, IMPC, FinnGen
  burden, ClinGen, Orphanet, Reactome pathways, IntAct/STRING interactions,
  ClinPGx), credible-set memberships at full volume, and the target
  annotation families. Each binding states its shortfall against the
  published release; the graph asserts what its pinned assets support, and
  never what they do not.