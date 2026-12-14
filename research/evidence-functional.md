# Contract research: functional / literature evidence + interaction datasets (OTP 26.12)

Scope: the 14 assigned datasets. `source/` = otp-26.12 release (input/intermediate pinned; output is never a source); `pipeline/` = reference only; row counts from the released parquet.

## Shared evidence recipe (applies to the 10 `evidence_*` datasets below)

All ten evidence transformers share `pts/transformers/evidence/utils/` (`datasource.py`,
`evidence.py`, `luts.py`, `run.py`). The recipe, in order:

1. **Harmonise** to a common `evidence_schema` (non-strict casts).
2. **Validate disease**: left-join `diseaseFromSourceMappedId` against a LUT from `output/disease` —
   each disease contributes its `id` **plus every `obsoleteTerms` entry**; the LUT is deliberately
   *not* deduplicated (duplicates fan out rows, later flagged `Duplicated`). Unmatched → `No valid disease`.
3. **Validate target**: left-join `targetFromSourceId` against a LUT from `output/target` — each target
   contributes `id`, every `proteinIds[].id` **and its `approvedSymbol`** (a gene *name* is an accepted
   identity). Unmatched → `No valid target`; optional biotype blocklist → `Invalid biotype`.
4. **Validate datasource**: keep only rows with this datasource's `datasourceId`.
5. **Assign `id`**: sha1 over the datasource's `unique_fields` joined with U+0001 (nulls as `'null'`).
   The field list is the identity contract and differs per datasource (see entries).
6. **Deduplicate**: within each `id`, one survivor by content-hash ordering (sha256 over all columns);
   the rest flagged `Duplicated`.
7. **Date**: `publicationDate` = earliest date among `literature` PMIDs in the publication LUT (from
   `input/literature/literature_export`, sources MED/PPR/AGR); `evidenceDate` = earliest of the five
   date columns present.
8. **Score** with a datasource expression; flag `No valid score` if null or outside [0, 1].
9. **Split**: `valid()` (empty `qualityControls`) → `output/…`; `invalid()` → `excluded/evidence/…`
   (not shipped in the download).

Re-derivation needs `output/disease`, `output/target` and the literature export. **The literature
export is absent from the download** — `publicationDate` cannot be reproduced for any of the ten, and
the three literature datasets below cannot be re-derived at all (see asset gaps).

---

## 1. evidence_cancer_biomarkers — 1,302 rows

*Disease-target evidence based on cancer biomarkers from the Cancer Genome Interpreter [Target-Disease].*

- **Assets** (`source/input/evidence/cancerbiomarkers/`): `associations.tsv` (TSV; upstream
  `cancerbiomarkers-2018-05-01.tsv` — **frozen 2018**), `diseases.jsonl` (ndjson: tumour-type name →
  EFO url), `sources.jsonl` (ndjson: source label/url, upstream dated 2026-11-05). Plus generated
  `output/drug_molecule` (drug name→id), `output/disease`, `output/target`, literature export (missing).
- **OT reference**: `pts/.../transformers/evidence/cancer_biomarkers.py`; `datamodels/.../outputs/evidence_cancer_biomarkers.py`.
- **Grain & identity**: one row per evidence key = (`datasourceId`, `datatypeId`, `drugFromSource`,
  `drugId`, `drugResponse`, `targetFromSourceId`, `diseaseFromSource`, `diseaseFromSourceMappedId`,
  `confidence`, `biomarkerName`); `id` = sha1 over exactly those. Alterations, literature, urls and
  biomarker structs are *collected sets* over the key, not part of it.
- **Semantics**: split `;`-lists (alterations, genes, tumour types, drugs, sources) and explode;
  alteration types are taken **cyclically** when fewer types than alterations; gene symbols go
  through a hard-coded override (`MLL`→`KMT2A`, `MLL2`→`KMT2D`, `C15orf55`→`NUTM1`) then upper-case;
  tumour type → disease by stripping `[ -]` from `PrimaryTumorTypeFullName`, joining `diseases.jsonl`
  on the normalised name, disease id = **last URL segment** of the EFO link; drug symbol →
  `drug_molecule` by name; `gDNA` HGVS parsed by regex into `CHROM_POS_REF_ALT` variant ids; `EXPR`
  alterations get GO ids by substring (`over`/`under`/`norm`); `Association` mapped by an exact-string
  dict to EFO/HP terms; literature = PMID extracted from `Source`; NCT sources become ClinicalTrials
  urls; `datatypeId` constant `affected_pathway`; **score constant 1.0**.
- **Absence & coverage**: null drug falls back to `DrugFullName`; `BIA`/`EXPR` types have no
  functional-consequence mapping; 1.3k rows covering only therapy-resistance biomarkers.
- **Semantic issues**:
  - Identity invented from names in three places: gene symbol (with an override dictionary), drug
    name, tumour-type normalisation; disease identity scraped from an EFO **URL**.
  - `datatypeId = affected_pathway` for all rows though content is mutation/expression/drug-response
    biomarkers — the label contradicts the data; score constant 1.0 with `confidence` kept but unscored.
  - Cyclic pairing of alteration types to alterations is an undocumented guess when counts differ.
  - 2018 associations vs 2026 sources: two vintages inside one dataset, no caveat column.

## 2. evidence_cancer_gene_census — 74,341 rows

*Disease-target evidence based on Cancer Gene Census provided by COSMIC [Target-Disease].*

- **Assets**: `source/input/evidence/cosmic.json.gz` (ndjson; upstream
  `gs://otar007-cosmic/archive/CTTV007-2022-01-19.json.gz` — **a 2022 archive**, not the live COSMIC
  feed). Plus `output/disease`, `output/target`, literature export (missing).
- **OT reference**: `pts/.../transformers/evidence/cosmic.py`; `datamodels/.../evidence_cancer_gene_census.py`.
- **Grain & identity**: `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`,
  `datasourceId`); `mutatedSamples` and `studyId` are **not** in the key — per-consequence sample
  counts ride along on an otherwise gene×disease row.
- **Semantics**: pass-through of COSMIC's own `resourceScore` (observed 0.25–1.0) as `score`;
  `directionOnTrait` = constant `'risk'` whenever a disease resolved; `directionOnTarget` =
  `GoF`/`LoF` from the **target** dataset's `TSorOncogene`, which is itself derived by substring
  matching cancer-hallmark attribute descriptions for `'oncogene'`/`'tsg'` (both → `bivalent`);
  `datatypeId` = `somatic_mutation` from source.
- **Absence & coverage**: rows without a mappable disease/target are flagged and excluded; the 2022
  archive means ~4 years of CGC additions are absent, unstated in the release.
- **Semantic issues**:
  - `directionOnTarget` has nothing to do with COSMIC: inferred from hallmark prose on the target
    record; `directionOnTrait='risk'` is a blanket assignment (shared helper), not a COSMIC claim.
  - `resourceScore` passes through with no documented provenance or policy for its scale.
  - Stale frozen input (2022) presented as current evidence.

## 3. evidence_clinical_precedence — 579,666 rows

*Disease-target evidence based on clinical trials, drug indications, and mechanism of action [Target-Disease, Drug].*

- **Assets**: **no pinned raw input.** Built entirely from generated datasets: `output/clinical_report`,
  `output/drug_mechanism_of_action`, `output/disease`, `output/target`, plus the (missing) literature
  export. In ekatlas terms this is a derived relation over derived relations.
- **OT reference**: `pts/.../transformers/evidence/clinical_precedence.py`; config step (settings `invalid_clinical_report_qc`).
- **Grain & identity**: `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`,
  `datasourceId`, `drugId`, `clinicalReportId`).
- **Semantics**: clinical reports filtered by a QC blocklist (`PHASE_IV_NOT_APPROVED`,
  `INDIRECT_PRIMARY_PURPOSE`, `OBSERVATIONAL_STUDY` — excluded reports go to `excluded/…`, not
  shipped); `diseases`/`drugs` structs exploded; joined **inner** to MoA on `drugId = chemblIds`,
  targets exploded from MoA; `literature` = PMIDs of trial references typed `result`/`derived`
  (background citations dropped); `datatypeId` = `clinical`; **score = clinical-stage score ×
  min(trial-stop-reason multiplier)** from two hard-coded tables (APPROVAL/PHASE_4/WITHDRAWAL = 1.0 …
  PRECLINICAL/UNKNOWN = 0.01; stop reasons `Negative`/`Safety_Sideeffects` = 0.5, else 1.0; null list
  → ×1.0); `directionOnTrait` = constant `'protect'` when a disease resolved; `directionOnTarget` =
  `LoF`/`GoF` from two hard-coded `actionType` string lists.
- **Absence & coverage**: a report becomes evidence only if its drug has an MoA entry with a target —
  silent inner-join dropout; observed score 0.005–1.0.
- **Semantic issues**:
  - The scoring tables and LoF/GoF action lists are pure code policy: no citation, no release note,
    no column recording *why* a row scored what it did.
  - `directionOnTrait='protect'` on every row with a disease — "clinical precedence" is not
    intrinsically protective; the field's meaning exists only in code.
  - The QC blocklist lives in `config.yaml` (exclusion policy as configuration), and the grain
    (report × disease × drug × target, many-to-many exploded) is never stated in the description.

## 4. evidence_crispr — 517 rows

*Disease-target evidence from unified analysis of whole-genome CRISPR/Cas9 screens from ProjectScore [Target-Disease].*

- **Assets** (`source/input/evidence/`): `project_score/mapped_diseases.tsv` +
  `project_score/cell_types.tsv` (upstream `gs://otar000-evidence_input/CRISPR/data_files/project_score_v2/`),
  `cell_passport.csv.gz` (Sanger Cell Model Passports), `input/ot_curation/mappings/biosystem/depmap_uberon_mapping.csv`.
  Plus generated `output/disease`, `output/target`, literature export (missing).
- **OT reference**: `pts/.../transformers/evidence/project_score.py` (transformer `project_score`, output `evidence_crispr`, `datasourceId='crispr'`); `datamodels/.../evidence_crispr.py`.
- **Grain & identity**: `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`, `datasourceId`).
- **Semantics**: `mapped_diseases.tsv` arrives **pre-mapped** (EFO `diseaseId`, ENSG `targetId` from
  the upstream Project Score pipeline — OT does no mapping); `cancerType == 'pancancer'` rows dropped;
  `PRIORITY` linearly rescaled 41.5→0.415, 100→1.0, clamped (input 36–83.8 → score 0.415–0.838);
  `diseaseCellLines` from Cell Model Passports (tissue→UBERON via DepMap mapping, MSI/MSS parsed,
  grouped per cancer type); `literature` = **constant PMID 38215750** on every row; `datatypeId` =
  `affected_pathway`.
- **Absence & coverage**: 517 rows — the upstream file is already a prioritised-hit selection whose
  criterion is not restated in the release.
- **Semantic issues**:
  - Rescale floor 41.5 is an undocumented threshold (lifts PRIORITY=36 rows to 0.415).
  - Every row cites one PMID: the evidence is "Project Score v2 said so", not per-hit literature.
  - `pancancer` exclusion is a scope filter with no stated policy.
  - Dataset `evidence_crispr`, datasource `crispr`, transformer `project_score`, upstream
    "ProjectScore v2" — four names for one concept.

## 5. evidence_crispr_screen — 21,631 rows

*Disease-target evidence derived from systematic gene perturbation assays of CRISPR knock-out screens [Target-Disease].*

- **Assets** (`source/input/evidence/crispr_screens/`): `brain_screens.json.gz` (CRISPRbrain API
  screen metadata incl. markdown Description), `brain_studies/*.csv.gz` (~60 per-study hit tables),
  curated mapping `input/ot_curation/mappings/disease/brain_crispr_studies.tsv` (studyId → disease +
  contrast; curation repo tag 26.11.5). Plus generated disease/target/literature (export missing).
- **OT reference**: `pts/.../transformers/evidence/crispr_screens.py`; `datamodels/.../evidence_crispr_screen.py`.
- **Grain & identity**: `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`,
  `datasourceId`, `studyId`).
- **Semantics**: `studyId` = study filename minus `.csv.gz`, `%20`→space (**identity from a
  filename**); files lacking a `Hit Class` column (CROP-seq) skipped; hits kept only for
  `Hit Class` ∈ {Positive, Negative Hit} → `statisticalTestTail` upper/lower; `P Value` →
  `resourceScore`; score = log10-rescaled p-value (0.5→0.0, 0.005→1.0, clamped); `geneticBackground`
  null when `WT`; `studyOverview` = first full-stop-ended paragraph of the markdown Description;
  `contrast` from mapping else Phenotype; multi-disease mappings (`', '`-split) exploded; `projectId`
  constant `crispr_brain`; `literature` from a **hard-coded 6-entry URL→PMID map**, null elsewhere.
- **Absence & coverage**: only brain/iPSC/microglia/neuron screens from one consortium; most rows
  have no literature; Hit-Class vocabulary is source-defined.
- **Semantic issues**:
  - Citation policy is a six-line dictionary in code; unmapped reference URLs silently lose their
    literature and `publicationDate` stays null.
  - `studyOverview` extraction is prose-parsing of markdown — meaning carried by regex.
  - "Positive/Negative Hit" equates screen direction with effect direction without a stated polarity
    convention; the disease mapping is manual curation versioned by repo tag, not content.

## 6. evidence_europepmc — 27,583,604 rows (21 files)

*Disease-target evidence derived from literature mining provided by Europe PMC [Target-Disease].*

- **Assets**: `intermediate/literature/cooccurrence` — **absent from the download** (pipeline
  intermediate). Its upstreams are equally absent: `intermediate/literature/match` ←
  `gs://otar025-epmc/ml02` (Europe PMC full-text entity annotation, not a pinned asset),
  `input/literature/PMID_PMCID_DOI.csv.gz` (missing), ontoma label LUT (intermediate); dating needs
  `input/literature/literature_export` (missing). **Not re-derivable from the downloaded assets.**
- **OT reference**: `pts/.../transformers/evidence/europepmc.py`; pyspark `literature_publication_match.py`, `literature_cooccurrence.py`; `datamodels/.../evidence_europepmc.py`.
- **Grain & identity**: one row per (publicationIdentifier, targetFromSourceId,
  diseaseFromSourceMappedId, year); `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`,
  `datasourceId`, `literature`) — the PMID list is part of identity, so re-mining the same paper with
  a different citation set yields a different id.
- **Semantics**: co-occurrences filtered to type `GP-DS`, `isMapped`, sentence text < 600 chars, and
  a 29-term blocklist of junk gene labels (`'S'`, `'s'`, `'U2'`, `'SNORA70'`, …); 11 named sections;
  `resourceScore` = **sum of per-sentence evidence scores**, kept only if > 1; `score` =
  min(resourceScore/100, 1.0) (observed score 0.02–1.0, resourceScore 2–2907);
  `textMiningSentences` keeps offsets, section, text; `pmcIds` collected where present.
- **Absence & coverage**: only mapped mentions count — mapping quality inherited opaquely from the
  match step; PMCID-only rows would lack `publicationYear`.
- **Semantic issues**:
  - Two undocumented numeric policies: the `resourceScore > 1` cut and the `/100` rescale.
  - The junk-term blocklist is hardcoded — exclusion policy in code, silently dropping legitimate
    genes whose label collides (`'S'`, `'U2'` are real symbols elsewhere).
  - "isMapped" hides an entire entity-resolution stage whose policy the evidence never states;
    identity includes the literature list.

## 7. evidence_expression_atlas — 238,857 rows

*Disease-target evidence based on differential expression data provided by Expression Atlas [Target-Disease].*

- **Assets**: `source/input/evidence/atlas.parquet` — a pre-shaped export already carrying
  `diseaseFromSourceMappedId`, ENSG `targetFromSourceId`, `studyId`, `contrast`, `resourceScore`
  (p-value), `log2FoldChangeValue`, `log2FoldChangePercentileRank`, `literature`, `confidence`,
  `biosamplesFromSource`, `studyOverview`. Plus generated disease/target/literature (export missing).
- **OT reference**: `pts/.../transformers/evidence/expression_atlas.py`; `datamodels/.../evidence_expression_atlas.py`.
- **Grain & identity**: `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`,
  `datasourceId`, `contrast`, `studyId`).
- **Semantics**: score = min(1, log10-rescaled p-value (0→0.0, 1e-10→1.0) × |log2FC|/10 ×
  percentileRank/100); **a null or NaN resourceScore makes the product null and the row scores 1.0**
  (mirroring spark's `array_min`); 18 biotypes (pseudogenes, rRNA, snoRNA/snRNA, IG/TR segments)
  flagged `Invalid biotype` via the target LUT.
- **Absence & coverage**: the input is an EBI-derived curated export — OT computes no
  differential expression; `confidence` passes through.
- **Semantic issues**:
  - **Missing p-value ⇒ maximum score.** Absence of statistics is silently promoted to the strongest
    evidence — a severe absence-semantics defect.
  - Divisors 10/100 and the log10 reference points are arbitrary rescale constants, no stated policy.
  - The biotype blocklist is exclusion policy in code, applied through the *target* dataset's biotype.

## 8. evidence_reactome — 10,749 rows

*Manually curated disease-target evidence based on reaction pathways sourced from Reactome [Target-Disease].*

- **Assets**: `source/input/evidence/reactome.json.gz` — upstream
  `gs://otar006-reactome/cttv006-2026-01-19-v95.json.gz`: **OT's own curated Reactome export**, not
  raw Reactome data (raw Reactome files under `input/reactome/` feed the separate `reactome` dataset,
  not this one). Plus generated disease/target/literature (export missing).
- **OT reference**: `pts/.../transformers/evidence/reactome.py`; `datamodels/.../evidence_reactome.py`.
- **Grain & identity**: `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`,
  `datasourceId`, `variantAminoacidDescriptions`, `targetModulation`, `reactionId`) — the code notes
  "order feeds the id, as in the spark config": **the list order of variant descriptions changes the
  identity**.
- **Semantics**: near pure pass-through of the curated file: disease (DOID `diseaseFromSourceId` +
  EFO `diseaseFromSourceMappedId`), UniProt `targetFromSourceId`, reaction id/name, pathway structs,
  `targetModulation` (e.g. `gain_of_function`), free-text `variantAminoacidDescriptions`;
  `datatypeId` = `affected_pathway`; **score is the constant 1.0**.
- **Absence & coverage**: rows without mapped disease/target flagged out; curation vintage 2026-01-19.
- **Semantic issues**:
  - Description says "sourced from Reactome" but the asset is an OT curation layer — double-curation
    provenance invisible in the release; identity depends on array ordering of a free-text list.
  - Constant score 1.0 with a `targetModulation` field whose vocabulary is source-defined prose.

## 9. evidence_uniprot_literature — 6,396 rows

*Protein-disease evidence based on literature curated by the Uniprot team [Target-Disease].*

- **Assets**: `source/input/evidence/uniprot_literature.json.gz` (upstream
  `gs://otar000-evidence_input/Uniprot_literature/json/…`). Plus generated disease/target/literature
  (export missing).
- **OT reference**: `pts/.../transformers/evidence/uniprot_literature.py`; `datamodels/.../evidence_uniprot_literature.py`.
- **Grain & identity**: `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`,
  `datasourceId`, **`diseaseFromSource`**) — the disease *label* is part of identity.
- **Semantics**: target identity is a UniProt accession (`targetFromSourceId`), resolved to
  `targetId` through the target LUT's proteinIds; `score` = confidence map {high: 1.0, medium: 0.5},
  anything else null → `No valid score` flag; `datatypeId` = `genetic_literature`; `literature` =
  curated PMID lists; `targetModulation` = `up_or_down`-style source values.
- **Absence & coverage**: some rows carry `diseaseFromSourceMappedId` (OMIM→MONDO), some do not — unmapped rows are flagged, not silently dropped.
- **Semantic issues**:
  - Including `diseaseFromSource` (a human label) in the identity means a UniProt re-wording of a
    disease name mints new evidence ids for the same assertion.
  - Confidence is a two-value source vocabulary mapped in code; `low` (if present) becomes null score.

## 10. evidence_uniprot_variants — 34,765 rows

*Disease-target evidence based on disease causing protein sequence alteration curated by the Uniprot team [Target-Disease].*

- **Assets**: `source/input/evidence/uniprot_variants.json.gz` (upstream
  `gs://otar000-evidence_input/Uniprot_variants/json/…`). Plus generated disease/target/literature
  (export missing).
- **OT reference**: `pts/.../transformers/evidence/uniprot_variants.py`; `datamodels/.../evidence_uniprot_variants.py`.
- **Grain & identity**: `id` = sha1 over (`targetId`, `targetFromSourceId`, `diseaseId`,
  `datasourceId`, `diseaseFromSource`, `variantRsId`, `variantId`, **`literature`**) — both the
  disease label and the whole citation list are identity.
- **Semantics**: as uniprot_literature, plus variant handling: `variantId` in `CHROM_POS_REF_ALT`
  form, `variantRsId` where known; long variant ids are hashed to `OTVAR_…` form
  (`hash_long_variant_identifiers`); same confidence score map; `datatypeId` = `genetic_association`.
- **Absence & coverage**: rows may lack `variantRsId` (null renders as `'null'` inside the identity hash).
- **Semantic issues**:
  - Variant identity is a coordinate string built upstream, with an OT-side length-based hashing
    rule — two identity regimes in one column.
  - Same label-in-identity problem as uniprot_literature, amplified by including `literature`.

## 11. interaction — 12,067,375 rows (2 files)

*Integration of molecular interactions … physical (IntAct), directional (Signor), pathway
(Reactome) or functional (STRINGdb) [Target].*

- **Assets** (`source/input/interaction/`): `intact-interactors.json` (1.4 GB IntAct `ot_graphdb` export 2026-11-10; **contains `source_database` = intact (740,573), reactome (27,354), signor (19,639)** — labels inside the IntAct file, not separate inputs), `string-links-detailed.txt.gz` + `string-links-full.txt.gz` (STRING v12.5 human), `HUMAN_9606_idmapping.dat.gz` (UniProt), `Homo_sapiens.GRCh38.chr.gtf.gz` (Ensembl 116), `rna_central_ensembl.tsv` (RNAcentral). Plus generated `output/target`.
- **OT reference**: `pts/.../transformers/interaction.py` (+ `interaction_view.py`); config step `interaction` (`scorethreshold: 0`, `string_version: 12.5`); `datamodels/.../interaction.py`.
- **Grain & identity**: one row per interaction key (`sourceDatabase`, `targetA`, `intA`,
  `intABiologicalRole`, `targetB`, `intB`, `intBBiologicalRole`, `speciesA`, `speciesB`).
  `interactionId` = **xxhash64 of the key columns (top bit cleared)** — an invented surrogate, not a
  source identifier; `count` = number of evidence rows; `scoring` = max `interactionScore`.
- **Semantics**: a gene-id LUT composed from four sources (target `proteinIds` + UniProt idmapping
  Ensembl/Gene_Name entries, RNAcentral ensembl mapping, HGNC xrefs, GTF CDS ENSG↔ENSP pairs).
  STRING: human pairs only (`9606.` prefix), `combined_score ≥ 0`, one evidence row per channel with
  score > 0 (8 channels; cooccurence/coexpression share MI:2231), `evidenceScore` = channel/1000.
  IntAct: one evidence row per exported evidence entry; `interactionScore` = score/1000 when > 1 else
  score. **Reverse direction added only for `reactome`/`intact`/`signor`** (STRING pairs stay as-is).
  Rows whose interactor A maps to no target are dropped; interactor B missing falls back to A.
  Unmapped human B ids → `excluded/interaction` (not shipped).
- **Absence & coverage**: `scoring` **null for all 101,051 reactome/signor rows** (their IntAct
  records carry no score); `targetB` may be null; released rows keep IntAct's raw role suffixes
  (`unspecified role-1`, `self-1`) although the current transformer strips them — **the release was
  built by a different rc than the workspace checkout** (manifest log line numbers diverge), so
  byte-reproduction needs the exact 26.12 rc.
- **Semantic issues**:
  - The description presents Signor and Reactome as sources; they are `source_database` labels inside
    one IntAct export, with different score semantics (null) and no separate provenance.
  - Directionality policy is asymmetric and undeclared: IntAct/Reactome/Signor pairs are duplicated
    in reverse, STRING pairs are not — counting "interactions" double-counts one family.
  - `interactionId` hashes display-ish columns including roles and species structs; any role
    normalisation change (like the `-1` strip) mints new ids. Score columns mix regimes: STRING
    combined/1000 vs IntAct /1000-if->1 vs null.

## 12. interaction_evidence — 22,620,749 rows (2 files)

*Experimental evidence supporting the 'interaction' dataset [Target].*

- **Assets**: same as `interaction` (no separate inputs).
- **OT reference**: `pts/.../transformers/interaction.py` (second output); `datamodels/.../interaction_evidence.py`.
- **Grain & identity**: one row per evidence entry; pair identity columns replaced by `interactionId`
  (FK to the hashed key). **No primary key** — a row is identified only by its full content.
- **Semantics**: IntAct evidence structs flattened (detection methods with MI identifiers, host
  organism, `pubmedId`, EBI `interactionIdentifier`, expansion method, MI types); STRING rows carry
  only the channel name as detection method, `evidenceScore` = channel/1000, null identifier/pubmed/host fields.
- **Absence & coverage**: diagonal union — IntAct-only fields null on STRING rows and vice versa;
  ~22.6M evidence rows for ~12.1M interactions.
- **Semantic issues**:
  - One table, two incompatible evidence models (curated MI-annotated experiments vs statistical channels), distinguished only by null fields — no `sourceDatabase` column survives.
  - FK points at a hash: evidence cannot be re-joined to a source record without recomputing the mapping.

## 13. literature_entity_lut — 190,883,430 rows (35 files; 23,529,428 distinct pmid)

*Unique list of entities identified for each literature entry [Literature].*

- **Assets**: `intermediate/literature/match` — **absent from the download**; upstream `gs://otar025-epmc/ml02` (Europe PMC full-text annotation output, not a pinned asset), `input/literature/PMID_PMCID_DOI.csv.gz` (missing), ontoma label LUT (intermediate). **Not re-derivable from the downloaded assets.**
- **OT reference**: `pts/.../pyspark/literature_entity_lut.py` (+ `literature_utils/`); `datamodels/.../literature_entity_lut.py`.
- **Grain & identity**: one row per (publication, entity): `pmid` + `keywordId` + `keywordType`
  (DS disease / GP gene-protein / CD chemical-drug), with date parts and `relevance`. No declared
  primary key; natural key (pmid, keywordId).
- **Semantics**: relevance is a **harmonic score** ported from Scala config: sections carry weights
  (title 1.0, abstract 0.8, concl 0.7, results 0.6, discuss 0.5, methods 0.3, other 0.1; unknown
  sections rank 100 / weight 0.01); per (pmid, section, keyword) weights collected, title collapsed
  to a single fixed 1.0, then `relevance = Σ weight_i / i²` over the rank-sorted list.
- **Absence & coverage**: 58.3M GP / 84.2M DS / 48.3M CD rows; null date parts when unparseable;
  entities exist only where Europe PMC's annotation mapped them.
- **Semantic issues**:
  - The model describes `pmid` as "Europe PubMed Central identifier (EPMCID)" but the column holds
    PubMed ids (example `1000336`) — description contradicts data.
  - Harmonic formula and section weights are scoring policy existing only in code comments
    referencing a Scala `reference.conf`; the unknown-section fallback (0.01) silently de-emits.

## 14. literature_vector — 57,568 rows (1 file; 100-dim vectors)

*Word to Vector representation of entity matches in literature [Literature].*

- **Assets**: `source/etc/model/w2v_model/` (trained Spark Word2Vec model, `data/` + `metadata/`; **present in the download**, though a pipeline-generated intermediate treated as input). Training input `intermediate/literature/match` is absent: the model can be reused, not retrained.
- **OT reference**: `pts/.../pyspark/literature_vector.py`, trained by `literature_embedding.py`; `datamodels/.../literature_vector.py`.
- **Grain & identity**: one row per vocabulary word; `word` is the declared primary key; columns
  `category`, `norm` (L2 norm), `vector` (double[100]).
- **Semantics**: Word2Vec trained on per-publication entity-token "sentences" (types DS/GP/CD,
  window 10, maxIter 3, minCount 2, step 0.02, sentences truncated to 100 tokens); at export
  **category is inferred from the word's string prefix**: `ENSG…`→target, `CHEMBL…`→drug, everything
  else→disease (observed 29,238 / 14,181 / 14,018).
- **Absence & coverage**: only words surviving minCount=2; vector space fixed at 100 dims.
- **Semantic issues**:
  - Identity-by-prefix: every non-ENSG/non-CHEMBL identifier (MONDO, EFO, …) is declared a disease
    without checking its ontology — category invented from a name pattern.
  - The dataset projects a trained black box; the release ships the model artifact rather than the
    training corpus, so the vectors' meaning is neither reproducible nor inspectable.

---

## Cross-cutting findings (top candidates for the ekatlas argument)

1. **Asset gaps**: the whole literature pipeline is missing — `input/literature/*` (PMID_PMCID_DOI,
   literature_export dating LUT) and `intermediate/literature/*` (match, cooccurrence). Blocks
   re-derivation of `evidence_europepmc`, `literature_entity_lut`, `literature_vector` (model shipped,
   corpus not) and `publicationDate` for all ten evidence datasets. `etc/model/w2v_model` is the one
   pipeline-generated artifact shipped as an input.
2. **Identity is rarely a source identity**: evidence `id` is sha1 over per-datasource field lists including human labels (`diseaseFromSource`, `biomarkerName`, `drugFromSource`), citation lists (`literature`) or array order (reactome); `interactionId` is xxhash64 over role/species structs; `studyId` is a filename; gene identity accepted from symbols (target LUT) and name overrides.
3. **Undocumented numeric policy everywhere**: europepmc `>1` cut and `/100`; expression_atlas `/10`, `/100` and **null p-value → score 1.0**; project_score 41.5 floor; crispr_screen log10 references 0.5/0.005; clinical_precedence stage/stop-reason tables; constant 1.0 scores.
4. **Exclusion policy lives in code/config**: biotype blocklists, europepmc junk-term list,
   clinical-report QC blocklist, `pancancer` filter, Hit-Class filter, STRING `9606.` filter.
5. **Blanket semantic fields**: `directionOnTrait` ('risk' for CGC, 'protect' for clinical
   precedence) and `directionOnTarget` (hallmark-prose substring matching; actionType lists) are
   assigned without source support — meaning exists only in the transformer.
6. **Release/checkout drift**: released `interaction` keeps role suffixes the current code strips;
   the 26.12 build used an rc differing from workspace HEAD. Byte-exact re-derivation must pin the rc.
