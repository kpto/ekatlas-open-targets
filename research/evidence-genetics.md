# Evidence contracts — genetics & cancer streams (OT 26.12)

Read-only research for re-imagining the Open Targets 26.12 release as an ekatlas graph. `source/` →
`/home/paul/data/otp-26.12` (release snapshot); `pipeline/` is reference only. Row counts measured on the
local snapshot with duckdb; some datamodels docstrings differ slightly (snapshot drift), both given.

## Cross-cutting facts (all ten datasets)

- **Shared post-processing recipe** (`pipeline/pts/src/pts/transformers/evidence/utils/`): validate
  disease via OnToma LUT (`diseaseFromSourceMappedId` → `diseaseId`), validate target via target LUT
  (`targetFromSourceId` → `targetId`), keep only rows with the datasource's `datasourceId`, assign
  `id` = sha1 of the datasource-specific `unique_fields` joined by U+0001 (field *order* is
  load-bearing), deduplicate by content hash, resolve `publicationDate` (earliest literature date)
  and `evidenceDate` (earliest of publicationDate/curationDate/releaseDate/…), compute `score`. Rows
  failing any check get a `qualityControls` flag (`No valid disease`, `No valid target`, `Duplicated`,
  `No valid score`, `Invalid biotype`) and go to `excluded/evidence/<source>` — **the download does
  not ship `excluded/`**, so failed rows are invisible: absence semantics are hidden from any
  consumer of `output/` alone.
- **`resourceScore` vs `score`**: `resourceScore` is the source-native number (p-value, q-value, L2G
  score, PhenoDigm 0–100); `score` is OT's [0,1] ranking signal. Several sources set `score` directly
  from an OT-chosen confidence map and publish no `resourceScore` (clingen, gene2phenotype,
  orphanet, genomics_england); eva has `score` but no `resourceScore`. **`datatypeId` is a
  per-datasource constant**, not content-derived: `genetic_literature` (clingen, gene2phenotype,
  genomics_england), `genetic_association` (orphanet, eva, gene_burden, gwas_credible_sets),
  `somatic_mutation` (intogen, eva_somatic), `animal_model` (impc).
- **Disease mapping** is always the OnToma LUTs (`source/intermediate/ontoma/disease_label_lookup_table.parquet`,
  `disease_id_lookup_table.parquet`), except eva/eva_somatic/gwas_credible_sets whose inputs arrive
  already mapped. Acronym policy differs: panel_app keeps acronym label mappings (`keep_acronyms=True`),
  all others drop them; impc disables spelling-variant retries. **Consumers**: each dataset feeds
  `view/evidence_<source>_view`, `_by_disease_and_target_view` (and `_by_variant_view` for eva,
  eva_somatic, gwas_credible_sets) — whole copies served by the Platform API
  (`pipeline/datamodels/.../views/evidence_views.py`).

## 1. evidence_gwas_credible_sets

1. **Dataset** — Disease-target evidence based on Locus-to-Gene (L2G) prediction on GWAS credible
   sets (croissant recordSet). 4,071,498 rows (docstring: 3,462,426).
2. **Assets** — transformer reads `output/l2g_prediction`, `output/credible_set`, `output/study` (all
   derived datasets). Pinned assets available for re-derivation:
   `source/intermediate/validated/credible_set/` + `validated/credible_set_variant/` (parquet;
   validated union over gwas/molqtl associations, QC'd from `intermediate/qc/{gwas,molqtl}/*/`),
   `source/intermediate/l2g_feature_matrix/` (geneId × credibleSetId + 31 features),
   `source/intermediate/l2g_{training_set,train_split,test_split}/`,
   `source/etc/model/locus_to_gene_model/classifier.skops` (+ `metrics.json`, `shap_background.parquet`).
   **Gap**: the study index (`studyId → diseaseIds, pubmedId, publicationDate`) is built from
   `input/gwas/*/study` and `input/molqtl/*/study` (staging-DAG fine-mapping outputs) — those raw
   assets are **not in the release download** (`input/` has no gwas/molqtl categories).
3. **OT reference** — `evidence/gwas_credible_sets.py` + `outputs/evidence_gwas_credible_sets.py`; step
   `transform evidence.gwas_credible_sets` (config.yaml ~2185); upstream `l2g_train`/`l2g_predict`,
   `credible_set.*`, `study`.
4. **Grain & identity** — one row per (predicted gene, study disease, GWAS credible set) with an L2G
   score ≥ threshold. `id` = sha1 of `targetId, targetFromSourceId, diseaseId, datasourceId,
   studyLocusId`; `studyLocusId` is an md5 FK to `credible_set.id`. Measured: 1,490,078 distinct loci,
   11,590 distinct diseases.
5. **Semantics** — filter L2G predictions by `score >= 0.05` (`locus_to_gene_threshold` in
   config.yaml); join credible sets for `studyId`; join study index, explode `diseaseIds` (one row per
   study disease); `targetFromSourceId` = geneId (Ensembl, model output);
   `diseaseFromSourceMappedId` = the study's mapped disease (inherited, not re-mapped); `literature`
   = `[pubmedId]` or null; `curationDate` = `publicationDate` if it *contains* a `\d{4}-\d{2}-\d{2}`
   substring; `resourceScore` = `score` = L2G score; `datatypeId` `genetic_association`; no direction
   fields.
6. **Absence & coverage** — predictions below 0.05 and studies with empty `diseaseIds` dropped;
   `literature` null for unpublished studies; `curationDate` null when publicationDate has no date
   substring (60,345 rows; otherwise curationDate == publicationDate exactly).
7. **Semantic issues** — (a) the 0.05 threshold is a magic number with no declared policy; (b) the
   date-substring match is a placeholder trap (the code comment admits `9999-99-99` would pass);
   (c) an evidence row's disease is the *study's* curated disease — a credible set fans out to every
   disease of its study, so the target–disease claim is delegated entirely to study curation; (d)
   `score` == `resourceScore` == a raw L2G model output with no stated calibration — "score" implies a
   comparable ranking signal but is an unnormalised model probability; (e) identity chains across
   datasets (`studyLocusId` → credible_set → study) with no provenance carried.

## 2. evidence_intogen

1. **Dataset** — Cancer-driver gene evidence from IntOGen's large-scale mutational data analysis. 4,223 rows.
2. **Assets** — `source/input/evidence/intogen/Compendium_Cancer_Genes.tsv` (4,478 rows, all
   `IS_DRIVER=True`; TSV) and `cohorts.tsv` — both from IntOGen 2024.06 data files
   (`gs://otar000-evidence_input/IntOgen/data_files/2024.06/`, per
   `source/etc/config/pis_evidence_intogen.yaml`); disease mapping
   `source/input/ot_curation/mappings/disease/cancer2EFO_mappings.tsv` (OT curation repo; cancer
   acronym → MONDO, with its own `Source` column e.g. "Dataset from intOGen").
3. **OT reference** — transformer `evidence/intogen.py`, schema `outputs/evidence_intogen.py` (datamodels),
   step `transform evidence.intogen` (config.yaml ~1135).
4. **Grain & identity** — one row per (driver gene, IntOGen cohort, mapped cancer type). `id` = sha1
   of `targetId, targetFromSourceId, diseaseId, datasourceId, cohortShortName`.
5. **Semantics** — genes ⋈ cohorts on `COHORT`; `targetFromSourceId` = HGNC `SYMBOL` (→ Ensembl via
   target LUT); disease via `CANCER` acronym ⋈ cancer2EFO (left join; unmapped → excluded);
   `resourceScore` = `QVALUE_COMBINATION`; `score` = log10-rescale of q-value: q=0.1 → 0.25, q=1e-10
   → 1.0, clamped to [0.25, 1] (`log10_rescaled_score`); `significantDriverMethods` = `METHODS` split
   on comma; `mutatedSamples` = one struct per row: `functionalConsequenceId` from `ROLE`
   (Act→SO_0002053, LoF→SO_0002054), `numberSamplesTested` = `numberMutatedSamples` = `SAMPLES`;
   `literature` from cohort `REFERENCE` (text after first colon; hardcoded 9-entry DOI→PMID map; `WEB…`
   → null); `directionOnTrait` = `risk` always; `directionOnTarget` = LoF if a LoF consequence present
   else GoF; `datatypeId` `somatic_mutation`.
6. **Absence & coverage** — `literature`/`publicationDate` null for web references and references
   without a colon; `diseaseId` null (excluded) for unmapped cancer acronyms; `evidenceDate`/
   `publicationDate` nullable.
7. **Semantic issues** — (a) **`numberMutatedSamples` is not a mutation count**: verified equal to
   `numberSamplesTested` (cohort size) on all 4,223 rows — the field name promises a quantity the
   pipeline never computes; (b) `mutatedSamples` always holds exactly one struct — a "list of counts
   by consequence" that cannot vary; (c) the rescale constants (0.1, 1e-10, floor 0.25) are
   undocumented policy; (d) `directionOnTrait='risk'` is hardcoded — a somatic driver's effect
   direction is asserted, not derived from IntOGen; (e) `ROLE` (a driver-detection role) is mapped onto
   SO sequence-ontology consequence terms, conflating two vocabularies; (f) the hardcoded DOI→PMID map
   is a lookup invented in code.

## 3. evidence_clingen

1. **Dataset** — Disease-target evidence from ClinGen Gene Disease Validity curation. 4,106 rows
   (docstring: 4,103).
2. **Assets** — `source/input/evidence/clingen.csv` (ClinGen gene-disease validity download; CSV with
   3 metadata rows, `+++` separators, header at row 6 — parser skips exactly 6 rows and assigns a fixed
   10-column list). Source URL in `source/etc/config/pis_evidence_clingen.yaml`.
3. **OT reference** — transformer `evidence/clingen.py`, schema `outputs/evidence_clingen.py`,
   step `transform evidence.clingen` (config.yaml ~959).
4. **Grain & identity** — one row per curated gene–disease classification as stated in the file.
   `id` = sha1 of `targetId, targetFromSourceId, diseaseId, datasourceId, diseaseFromSource, studyId,
   allelicRequirements` (order feeds the id).
5. **Semantics** — `targetFromSourceId` = `GENE SYMBOL` string (the `GENE ID (HGNC)` column is parsed
   but **dropped**); disease mapped via OnToma label LUT + id LUT (`DISEASE ID (MONDO)` column, e.g.
   `MONDO:0013212`); `confidence` = `CLASSIFICATION`; `score` = OT mapping {Definitive 1.0, Strong
   1.0, Moderate 0.5, Limited 0.01, Disputed 0.01, Refuted 0.01, No Known Disease Relationship 0.01};
   `studyId` = `GCEP` (expert-panel **name**); `allelicRequirements` = `[MOI]`; `urls` = `[ONLINE
   REPORT]`; `releaseDate` from `CLASSIFICATION DATE` (mixed UTC/zone-less timestamps, both parsed as
   UTC); `datatypeId` `genetic_literature`; no direction fields, no `resourceScore`.
6. **Absence & coverage** — classifications outside the map → null score → `No valid score` →
   excluded. Measured confidence mix: Definitive 2,631; Limited 590; Moderate 479; Disputed 215;
   Strong 87; No Known Disease Relationship 53; Refuted 51.
7. **Semantic issues** — (a) **refutations are published as evidence**: Refuted/Disputed/No Known
   Disease Relationship rows all carry `score = 0.01` — a consumer reading `score` as support sees weak
   positive evidence where ClinGen states the relationship is absent or disputed; the 0.01 floor also
   collapses Limited (weak evidence) with Refuted (counter-evidence); (b) gene identity is a symbol
   string — the source's own HGNC id is read then discarded; (c) `studyId` is an expert-panel name, an
   identity invented from a label; (d) the date parsing encodes a spark session-locality quirk
   (zone-less timestamps read as UTC) as documented behaviour; (e) fixed `skip_rows=6` makes the parse
   depend on the file's exact metadata preamble; (f) the score map is an OT policy choice stated nowhere
   in the data.

## 4. evidence_gene2phenotype

1. **Dataset** — Disease-target evidence curated by the Gene2Phenotype consortium. 4,905 rows
   (docstring: 4,884).
2. **Assets** — seven panel CSVs under `source/input/evidence/gene2phenotype/`: `cancer.csv`,
   `cardiac.csv`, `dd.csv`, `ear.csv`, `eye.csv`, `skeletal.csv`, `skin.csv` (EBI G2P panel downloads,
   `pis_evidence_gene2phenotype.yaml`). Read **by column position** against a 24-field schema
   (`pipeline/pts/src/pts/schemas/gene2phenotype.py`) — the files' own header names are not used because
   they are "not stable".
3. **OT reference** — transformer `evidence/gene2phenotype.py`, schema `outputs/evidence_gene2phenotype.py`,
   step `transform evidence.gene2phenotype` (config.yaml ~1097).
4. **Grain & identity** — one row per gene–disease pair in a panel file; `studyId` = panel name(s)
   (semicolon-joined string, e.g. `DD; Eye`). `id` = sha1 of `targetId, targetFromSourceId, diseaseId,
   datasourceId, diseaseFromSource, allelicRequirements, studyId`.
5. **Semantics** — `targetFromSourceId` = gene symbol; `diseaseFromSourceId` = `disease MONDO` column
   else `OMIM:` + `disease mim` (unless it contains "No disease mim"); `diseaseFromSource` = disease name
   with a leading `…-related ` prefix stripped (Java-style regex); `variantFunctionalConsequenceId` =
   highest-ranked of the semicolon-separated consequence terms under a 7-term rank map (uncertain <
   cis-regulatory < UTR < increased < decreased < altered structure < absent gene product → SO terms);
   `confidence` score {definitive 1.0, both RD and IF 1.0, strong 1.0, moderate 0.5, limited 0.01};
   `directionOnTarget`: SO_0002315 (increased product level) → GoF, SO_0002317 (absent product) → LoF,
   else null; `directionOnTrait` = `risk` when disease present; `literature` = `publications` split on
   `;`; `datatypeId` `genetic_literature`.
6. **Absence & coverage** — `diseaseFromSourceId` null when neither MONDO nor OMIM given; unmapped
   disease label → null `diseaseId` → excluded; `literature`, `publicationDate` nullable; panels
   contribute 79–2,482 rows each (DD largest).
7. **Semantic issues** — (a) the `-related` prefix strip **rewrites the curated disease label**
   ("BRIP1-related Fanconi anemia" → "Fanconi anemia"): the published label is no longer the source's
   claim, and the gene-specific qualifier G2P curated is destroyed; (b) several curated molecular
   mechanisms collapse into one SO term by an undeclared OT rank order — the lower-ranked terms vanish;
   (c) the confidence vocabulary mixes strength categories (definitive/strong/moderate/limited) with a
   method descriptor ("both RD and IF") on one ordered scale; (d) `limited` → 0.01 repeats the clingen
   conflation of weak evidence with near-irrelevance; (e) panel membership is a semicolon string, not a
   list — `studyId` "DD; Eye" is one opaque value; (f) positional reading means the schema is column
   order: a source column reorder silently corrupts the dataset.

## 5. evidence_orphanet

1. **Dataset** — Curated rare disease–target evidence from Orphanet. 6,784 rows (docstring: 6,781).
2. **Assets** — `source/input/evidence/orphanet.xml` (Orphanet `en_product6.xml`, JDBOR 1.3.42 /
   Orphanet 4.1.8, dated 2026-06-23; 4,245 disorders; XML). URL in
   `source/etc/config/pis_evidence_orphanet.yaml`.
3. **OT reference** — transformer `evidence/orphanet.py`, schema `outputs/evidence_orphanet.py`,
   step `transform evidence.orphanet` (config.yaml ~927); XML schema in `pts/schemas/orphanet.py`.
4. **Grain & identity** — one row per Orphanet disorder–gene association that survives exclusion.
   `id` = sha1 of `targetId, targetFromSourceId, diseaseId, datasourceId, diseaseFromSourceId`.
5. **Semantics** — parse `DisorderList/Disorder/DisorderGeneAssociationList`; gene identity = first
   Ensembl xref containing `ENSG` (`targetFromSourceId`), `targetFromSource` = gene **description**
   ("kinesin family member 7", not a symbol); six association types excluded (major susceptibility
   factor, fusion gene, candidate gene tested, role in the phenotype of, biomarker tested in,
   disease-causing *somatic* mutation(s) in); `confidence` = `DisorderGeneAssociationStatus` (`Assessed`
   → 1.0, `Not yet assessed` → 0.5); `variantFunctionalConsequenceId` from association type (LoF →
   SO_0002054, GoF → SO_0002053, generic germline / modifying → null); `alleleOrigins` =
   `['germline', 'somatic']` **hardcoded for every row** (verified: all 6,784); `literature` = `[PMID]`
   entries from `SourceOfValidation`; `datatypeId` `genetic_association`; `directionOnTrait` = `risk`;
   `directionOnTarget` from the SO term.
6. **Absence & coverage** — associations with no Ensembl xref are dropped (no symbol fallback, no record
   of the loss); `SourceOfValidation` without `[PMID]` → `literature` null; diseases without OrphaCode
   skipped; disease mapped by label + `Orphanet_<code>` id via OnToma LUT.
7. **Semantic issues** — (a) **`alleleOrigins` is invented**: every row asserts germline *and* somatic
   origin regardless of the source, whose association type usually says "germline mutation(s)" — and the
   one somatic association type is excluded, so the field contradicts the source in both directions;
   (b) the exclusion list is an undocumented policy deciding what counts as a disease-causing
   association; (c) `Not yet assessed` → 0.5 gives unassessed pairs half a point, indistinguishable at
   any score threshold from genuinely assessed ones; (d) gene identity takes the first ENSG xref and
   silently drops any others; (e) `Orphanet_166024`-style ids are OT's own prefixed namespace, resolved
   downstream by the id LUT.

## 6. evidence_eva

1. **Dataset** — Disease-target evidence from ClinVar germline variation, provided by the European
   Variation Archive (EVA). 3,670,754 rows.
2. **Assets** — `source/input/evidence/eva.json.gz` — a single ndjson (4,228,796 rows) copied from
   `gs://otar012-eva/disease-target-evidence/cttv012-${eva_version}.json.gz`, `eva_version`
   `2026-07-23` (`source/etc/config/pis_evidence_eva.yaml`). **The input is not raw ClinVar**: it is an
   OT/EVA harmonised evidence export already carrying Ensembl `targetFromSourceId`, mapped
   `diseaseFromSourceMappedId`, SO `variantFunctionalConsequenceId`, `clinicalSignificances`, `confidence`
   and `cohortPhenotypes`. The same file feeds both eva and eva_somatic (split by `datasourceId`: mostly
   `eva`, a small `eva_somatic` minority).
3. **OT reference** — transformer `evidence/clinvar.py`, schema `outputs/evidence_eva.py`,
   step `transform evidence.clinvar` (config.yaml ~1731).
4. **Grain & identity** — one row per ClinVar variant–condition record (RCV accession) × gene. `id` =
   sha1 of `targetId, targetFromSourceId, diseaseId, datasourceId, studyId, variantId` (`variantId`
   nullable — a null hashes as the string `null`).
5. **Semantics** — the pipeline does **no** gene/disease/consequence mapping (already done upstream): it
   validates against disease/target LUTs, deduplicates, then scores `score` = max of
   `clinicalSignificances` under a 21-value map (pathogenic 0.9, likely pathogenic 0.7, uncertain
   significance 0.3, benign/not provided 0.0, …) **plus** a review-confidence bonus (practice guideline
   0.1, expert panel 0.07, multiple submitters 0.05, single submitter/conflicting 0.02, no assertion
   0.0), rounded to 2 decimals; `directionOnTrait` from a substring regex over the concatenated
   significances (`pathogenic` → risk, `protect` → protect, both → null); `directionOnTarget` = LoF for
   7 SO terms; `evidenceDate` = `releaseDate` (the EVA export date, not the clinical data date);
   `datatypeId` `genetic_association`.
6. **Absence & coverage** — `alleleOrigins`, `allelicRequirements`, `variantRsId`, `variantHgvsId`,
   `variantId`, `literature`, `publicationDate` all nullable; `literature` is null on 3,635,743 of
   3,670,754 rows (99%); ~549k input rows are lost to validation/dedup (unmapped disease/target,
   duplicates) into the unshipped `excluded/` partition.
7. **Semantic issues** — (a) **the raw asset is already an interpretation**: ClinVar → Ensembl/SO/MONDO
   harmonisation happens in the upstream EVA/OTAR export, outside this pipeline and the release's
   documentation — a consumer cannot audit it from the pinned inputs; (b) `score` adds two incommensurable
   axes (clinical significance × review status) — 0.92 means "pathogenic, single submitter" but the
   additive policy is arbitrary and nowhere stated in the data; (c) the direction regex matches
   substrings: **`conflicting classifications of pathogenicity` contains `pathogenic`, so 37,259 rows with
   explicitly *conflicting* interpretations get `directionOnTrait = 'risk'`** (verified in the output) —
   ambiguity is published as direction; (d) `evidenceDate` is the export vintage, mislabelled as
   "earliest data for the evidence"; (e) `variantId` is part of the identity yet nullable — rows differing
   only by a missing variant hash the literal `null`.

## 7. evidence_eva_somatic

1. **Dataset** — Disease-target evidence from ClinVar somatic variation via EVA. 8,875 rows.
2. **Assets** — identical to evidence_eva: `source/input/evidence/eva.json.gz`, rows with
   `datasourceId = 'eva_somatic'` only (the germline/somatic split is a field value in the shared
   export, not separate source files).
3. **OT reference** — transformer `evidence/clinvar_somatic.py` (reuses `clinvar.run_eva` with
   `EVA_SOMATIC`), schema `outputs/evidence_eva_somatic.py`, step `transform evidence.clinvar_somatic`
   (config.yaml ~1768).
4. **Grain & identity** — same as eva: one row per (RCV variant–condition record × gene), `id` = sha1 of
   the same six fields under `datasourceId = 'eva_somatic'`.
5. **Semantics** — as eva; `datatypeId` `somatic_mutation`; the model closes `alleleOrigins` to
   `['somatic']` and makes `variantHgvsId` non-nullable (unlike eva).
6. **Absence & coverage** — as eva; the somatic subset is tiny (8,875 rows), so every coverage quirk of
   the export bites harder here.
7. **Semantic issues** — all of eva's issues apply (upstream-mapped provenance, additive score,
   substring direction regex, export-vintage dates), plus: (a) germline vs somatic is a *datasource label
   inside one undifferentiated export file* — the split policy is one equality filter, and nothing in the
   asset states how EVA decided a record is somatic; (b) `datatypeId` `somatic_mutation` is asserted by
   the datasource constant, not by any variant-level property.

## 8. evidence_gene_burden

1. **Dataset** — Evidence from testing the aggregated effect of variants (burden tests), "curated from
   the literature by the Open Targets team". 55,959 rows (docstring: 55,611).
2. **Assets** — nine sub-sources under `source/input/` (URLs in
   `source/etc/config/pis_evidence_gene_burden.yaml`):
   - AZ PheWAS: `evidence/gene_burden/astrazeneca/azphewas-com-470k-phewas-{binary,quantitative}/`
     (parquet dirs) + `azphewas_com_genes_UK_Biobank_470k.csv` + `azphewas_com_phenotypes_UK_Biobank_470k.csv`
   - OT curation: `ot_curation/gene_burden/curated_evidence.tsv` (TSV; 8,109 rows: REGENERON 7,747,
     ASC 102, AMP-PD 22, OTAR022 21, Epi25 2, blank 212)
   - Genebass: `evidence/gene_burden/genebass/*.parquet` (1,000+ parts); FinnGen R12:
     `finngen/finngen.txt.gz` + `finngen/phenos` (endpoint manifest JSON)
   - CVDI: `evidence/gene_burden/cvdi.xlsx` (Nature Genetics suppl.); Genes & Health: `genes_health.xlsx`
     (suppl.); BRaVa: `brava.xlsx` (medRxiv preprint suppl.)
   - SCHEMA2: `evidence/gene_burden/schema/gene_results.tsv.bgz`; BipEx: `bipex/gene_results.tsv.bgz`
3. **OT reference** — `evidence/gene_burden/` package (`__init__.py` union +
   `az/curated/genebass/finngen/cvdi/genes_and_health/brava/schema/bipex/exome_browser/`), schema
   `outputs/evidence_gene_burden.py`, step `transform evidence.gene_burden` (config.yaml ~808).
4. **Grain & identity** — one row per (gene, trait, statistical method, project) burden result. `id` =
   sha1 of `targetId, targetFromSourceId, diseaseId, datasourceId, ancestryId, diseaseFromSource,
   statisticalMethod, projectId`.
5. **Semantics** — per-sub-source significance policy (all hardcoded): AZ p ≤ 1e-7; Genebass p ≤ 6.7e-7,
   categorical traits dropped; SCHEMA p < 6.84e-5 (preprint's 5% FDR), per gene the more significant of
   `ptv`/`ptv_mis`; BipEx genes flagged `fdr_five_percent_significant`; FinnGen Bonferroni `0.05/n_genes`
   on `10^-LOG10P`; CVDI per-mask FDR-1% cutoffs read from the workbook's ST3 sheet; curated file taken
   as written. p = 0 replaced by the smallest positive p in the input; mantissas ≥ 10 normalised, then
   `distinct` merges rows. Diseases mapped by OnToma LUTs, falling back to the source's own id.
   Per-sub-source metadata is hardcoded: projectId, cohortId, ancestry + HANCESTRO id, literature PMID
   (AZ 34375979, Genebass 36778668, FinnGen 36653562, CVDI 39210047, SCHEMA 42818077), studySampleSize
   (FinnGen 500348, CVDI 748879), method description texts. `score` = log10-rescale of p-value (1e-7 →
   0.25, 1e-17 → 1.0, floor 0.25); `directionOnTrait` from OR > 1 / < 1 or beta > 0 / < 0;
   `directionOnTarget` = `LoF` always; `datatypeId` `genetic_association`; `sex` enum {men, women} only
   from the curated file.
6. **Absence & coverage** — binary traits carry `oddsRatio`(+CI), quantitative carry `beta`(+CI), the
   other triple null; `literature` is the single hardcoded PMID, not the evidence's own citations; 212
   curated rows have empty `projectId` (193 in output after dedup); unmapped disease → excluded. Measured
   output mix by projectId: AZ 27,736; BRaVa 9,098; REGENERON 7,681; Genebass 7,375; CVDI 1,658; G&H
   1,513; FinnGen 498; null 193; ASC 102; SCHEMA 40; BipEx 33; OTAR022 21; AMP-PD 9; Epi25 2.
7. **Semantic issues** — (a) **nine different significance policies**, each a magic number or a flag in
   code (1e-7, 6.7e-7, 6.84e-5, FDR-1% cutoffs, Bonferroni 0.05/n, browser flags), none declared in the
   dataset's meaning — "which tests count" is unknowable from the data; (b) `directionOnTarget = 'LoF'`
   is asserted for *every* row, including synonymous-variant burden tests (Genebass `synonymous`, AZ
   `syn`) — the field contradicts the variant mask the row is about; (c) `literature` is one hardcoded
   source paper per sub-source, presented as the study's publications — a citation policy, not provenance
   of the row; (d) the curated sub-source (15% of rows, incl. all REGENERON/AMP-PD/OTAR022/Epi25 rows) is
   OT's own manual curation whose policy lives in a TSV, not in the pipeline or release docs; (e)
   zero-p-value substitution *fabricates* a p-value (the smallest observed positive p), so
   `resourceScore`/`score`/mantissa/exponent are not the reported values; (f) the `ancestry` vocabulary
   mixes HANCESTRO codes (`EUR`) with labels (`European`, `finnish`) and BRaVa's `SAS` has no id at all;
   (g) disease labels are source codes ("41202#N762#Acute vulvitis" — UK Biobank field ids); (h)
   normalise-then-distinct can silently merge rows differing only in p-value representation.

## 9. evidence_genomics_england

1. **Dataset** — Curated disease-target evidence from Genomics England PanelApp. 43,053 rows (docstring:
   42,560).
2. **Assets** — `source/input/evidence/panelapp/panel_app.tsv` (gene-list TSV,
   `All_genes_20260511_public_v1plus_panels-1.tsv` via
   `gs://otar000-evidence_input/GenomicsEngland/`) and `source/input/evidence/panelapp/panels.jsonl`
   (panel JSON fetched from the PanelApp API, `pis_evidence_panel_app.yaml`; used for literature per
   panel+symbol).
3. **OT reference** — transformer `evidence/panel_app.py`, schema `outputs/evidence_genomics_england.py`,
   step `transform evidence.panel_app` (config.yaml ~1032); schemas in `pts/schemas/panel_app.py`.
4. **Grain & identity** — one row per (gene, panel, split phenotype). `id` = sha1 of `targetId,
   targetFromSourceId, diseaseId, datasourceId, diseaseFromSource, studyId` (`studyId` = PanelApp panel
   id as string).
5. **Semantics** — keep genes with `List` ∈ {green, amber}, `Panel Version` ≥ 1.0 (float cast), `Panel
   Status = PUBLIC`; phenotype strings get 9 hardcoded regex repairs before splitting (four specific
   malformed disease names, curly braces, phenotypes glued after an OMIM number, whitespace), then split
   on `;`, then per-part cleanup strips "(no OMIM number)"-style phrases and PMID mentions; ids extracted
   by regex — OMIM (6 digits, preferred) else Orphanet/HP/MONDO namespace; when both label and id come
   out empty the **panel name becomes the disease label**; `literature` = PMIDs regex-extracted from
   `panels.jsonl` publications (drops `0`, >8-digit ids, one hardcoded garbage string); `score` =
   {amber 0.5, green 1.0}; diseases mapped via OnToma LUTs **keeping acronym mappings**;
   `allelicRequirements` = `[Mode of inheritance]`; `cohortPhenotypes` = cleaned phenotype list;
   `datatypeId` `genetic_literature`; no direction fields, no `resourceScore`.
6. **Absence & coverage** — `diseaseFromSource`/`diseaseFromSourceId` nullable in the model (label falls
   back to panel name); rows whose phenotype maps to nothing get null `diseaseId` → excluded; `literature`
   null when the panel JSON has none; red genes and draft (version < 1) and non-public panels never
   appear. Measured: green 38,258, amber 4,795.
7. **Semantic issues** — (a) **red genes are dropped entirely** — an undocumented policy that turns
   PanelApp's "insufficient/rejected evidence" tier into silence rather than counter-evidence; (b) the
   per-release regex repair list is ad-hoc data cleaning that silently *is* the dataset's semantics —
   next release, next malformed string, next behaviour; (c) when phenotype parsing fails the panel name
   is published as the disease label — a disease identity invented from a panel title; (d)
   `green`/`amber` → 1.0/0.5 collapses PanelApp's rating (which encodes evidence types and expert
   review, not a scalar) into a score with no caveat carried; (e) `keep_acronyms=True` here vs `False`
   everywhere else — the disease-mapping policy is inconsistent across sources with no declared reason;
   (f) `Panel Version >= 1.0` is an implicit QC policy (draft panels excluded); (g) literature is
   regex-mined from free text, with a hardcoded exclusion for one known-bad value.

## 10. evidence_impc

1. **Dataset** — Evidence from mouse knock-out models whose phenotypes are mapped to human diseases by
   the PhenoDigm algorithm; data provided by IMPC. 893,414 rows locally (docstring: 4,659,348 — the
   largest drift; the snapshot and the docstring's release differ).
2. **Assets** — `source/input/impc/`: `gene_gene.csv`, `ontology_ontology.csv`, `mouse_model.csv`,
   `disease.csv`, `disease_model_summary.csv`, `ontology.csv` (IMPC phenodigm Solr exports,
   `pis_impc.yaml`), `MGI_Gene_Model_Coord.rpt`, `MGI_PhenoGenoMP.rpt`, `mp.json` (MGI reports); plus
   `source/input/target/genenames/hgnc_complete_set.tsv` (HGNC) for the human gene mapping.
3. **OT reference** — transformer `evidence/impc.py` + `transformers/impc_common.py`, schema
   `outputs/evidence_impc.py`, step `transform evidence.impc` (config.yaml ~990); `pts/schemas/impc.py`.
4. **Grain & identity** — one row per (human gene, disease) after dedup: among all mouse models of a
   gene-disease pair, only the top-`resourceScore` row survives (ties broken by MGI model id, disease id,
   marker MGI id, mouse Ensembl id). `id` = sha1 of `targetId, targetFromSourceId, diseaseId,
   datasourceId, biologicalModelGeneticBackground, targetInModel, biologicalModelAllelicComposition,
   diseaseFromSource`.
5. **Semantics** — `resourceScore` = PhenoDigm `disease_model_avg_norm` (0–100); rows below
   `score_cutoff = 41` dropped (config setting; null scores dropped); mouse gene → human gene via
   `MGI_Gene_Model_Coord.rpt` (MGI → mouse Ensembl) ⋈ `gene_gene.csv` (mouse → HGNC) ⋈
   `hgnc_complete_set.tsv` (HGNC → human Ensembl), inner joins throughout; mouse model phenotypes
   (`model_phenotypes`, MP terms) and disease HP phenotypes matched through the `ontology_ontology`
   MP→HP crosswalk; `literature` from `MGI_PhenoGenoMP.rpt` references for the model's phenotypes (per
   model + MGI gene); diseases mapped via OnToma LUTs with spelling retries **off**; `score` =
   resourceScore / 100; `directionOnTrait` = `risk`, `directionOnTarget` = `LoF` — both assigned
   unconditionally; `datatypeId` `animal_model`; `diseaseModelAssociatedModelPhenotypes` = *all* model
   phenotypes (matched or not), `diseaseModelAssociatedHumanPhenotypes` = only the matched ones.
6. **Absence & coverage** — `diseaseModelAssociatedHumanPhenotypes` and `literature` nullable;
   `biologicalModelId` null for non-MGI model ids (regex `^MGI:[0-9]+$` after stripping `#…`); models
   below cutoff absent with no trace; measured score range [0.41, 1.0] confirms the cutoff.
7. **Semantic issues** — (a) **`score_cutoff = 41` is an undeclared magic threshold** on a 0–100
   similarity scale — why 41, and what it excludes, exists only in config.yaml; (b) `score` = PhenoDigm/100
   re-labels a phenotype-similarity metric as a disease-target score with no stated calibration; (c)
   `directionOnTarget = 'LoF'` is asserted for every row although allelic compositions include knock-ins
   and point mutations — the field misstates the model's mechanism; (d) dedup keeps only the best model
   per gene-disease pair: the number of supporting models is invisible, and "one row" silently means "the
   strongest of many"; (e) the mouse→human identity chain (MGI → mouse Ensembl → HGNC → human Ensembl)
   resolves ambiguity by inner-join dropout — unmapped genes vanish without a record; (f) the
   model-phenotype list mixes matched and unmatched phenotypes in one field, distinguishable only by
   comparing with the human list; (g) `diseaseFromSourceId` carries OMIM/Orphanet ids resolved by OnToma —
   the disease claim is "the model resembles a disease whose term maps to X", a similarity assertion no
   consumer of `score` can recover.
