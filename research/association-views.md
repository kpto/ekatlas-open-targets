# Association matrices & prioritisation views — OT 26.12 contracts

Read-only research for re-imagining the OT 26.12 release as an ekatlas graph. Inspected:
`croissant.json`, output parquet schemas (duckdb), `pipeline/pts` transformers + `config.yaml`,
`pipeline/datamodels`, `pipeline/orchestration`, and the release tree (`source/input`,
`source/intermediate`, `source/etc`).

**Asset gaps in the downloaded release** (`fetch_input.sh` rsynced only a subset of `input/`
categories — verified by listing):

- `input/gwas/`, `input/molqtl/` — **missing**: raw fine-mapping results feeding
  `credible_set`/`credible_set_variant`; only `intermediate/qc/*` and `intermediate/validated/*` survive.
- `input/l2g/` — **missing** (OTG gold standard JSON, predefined test split); `intermediate/l2g_*` and `etc/model/` are present.
- `input/openfda/` — **missing** (FAERS archives + blacklisted events): `pharmacovigilance` not re-derivable from raw here.
- `input/literature/`, `input/genetics/` — missing (referenced by evidence/L2G steps, not directly by this batch).
- The L2G feature matrix is built by **gentropy** (external tool), not pts
  (`etc/config/gentropy_l2g_feature_matrix.yaml`: colocalisation, credible_set(+variant),
  interaction, enhancer_to_gene, study/target/variant indexes); `intermediate/l2g_feature_matrix` ships as a given asset.

---

## Part 1 — The association machinery (deep dive)

Files: `pipeline/pts/src/pts/transformers/association/{__init__,scoring,harmonic,novelty,evidence}.py`,
wired in `pts/config.yaml` step `association` (64 targetId-hash buckets; partitioning only).

### Inputs
- `output/evidence_*` (glob): every evidence dataset (targetId, diseaseId, datasourceId,
  datatypeId, score, evidenceDate). Each derives from `input/evidence/*` via the `evidence.*` transformers.
- `output/disease`: disease index with EFO `ancestors` — used for propagation.
- **Datasource weights**: `settings.datasource_weights` in `pts/config.yaml` (~lines 1606-1690):
  24 datasources with `weight` (0.2/0.5/1.0), `datatypeId`, `toPropagate` (bool). **Not an input
  asset** — hardcoded config with no documented derivation. (`input/evidence/project_score/` is
  *not* the weights: it is the CRISPR Project Score evidence input — `mapped_diseases.tsv`,
  `cell_types.tsv` — feeding `output/evidence_crispr`.)

### Direct vs indirect
- **Direct** (`*_direct`): evidence used exactly as published — each row keeps the diseaseId the
  source stated. "Direct" = *no ontology propagation*, not "high quality".
- **Indirect** (`*_indirect`): `evidence.expand_disease` splits by the weights' `toPropagate`
  flag. For `toPropagate=true` sources, each row joins the disease's own id **plus all EFO
  ancestors**, so evidence about a specific disease also scores every ancestor. `toPropagate=false`
  sources (only `expression_atlas` in 26.12) pass through unchanged into *both* datasets.
- Consequence: indirect scores of ancestor diseases mix specific and propagated evidence with no
  marker of which is which.

### Scoring pipeline (`scoring.py`, `harmonic.py`, `evidence.py`)
1. **Prepare** (`prepare_evidence`): keep `score > 0` (hard filter). Year = leading 4-digit year
   of `evidenceDate`, clipped at `current_year` (= wall-clock year at run time); **missing/unparseable
   date → `current_year + 1`** ("from the future", see novelty).
2. **Per-datasource score** (`aggregate_by_datasource`): group by (target, disease, datasource,
   datatype, year); per year keep **top-50 scores** (`MAX_SCORES=50`). Rolling window over `year`
   with period `100000i` — effectively **cumulative** ("all evidence up to that year"). Pooled
   top-50 lists re-sorted, capped at 50, then **harmonic sum** `Σ score_i / rank_i²` (rank 1..50),
   divided by `MAX_HARMONIC_SUM = Σ_{i=1..1000} 1/i² ≈ 1.6439` → score ∈ [0, ~0.989]. The
   normaliser assumes 1000 contributors while the cap is 50, so a perfect pair reaches only
   ≈ 1.6251/1.6439 ≈ 0.989 — **never 1.0**, despite the model documenting `[0,1]`.
3. **Overall** (`aggregate_overall`): each datasource score × config **weight**, then per-datasource
   **cumulative max** ("best so far"), harmonic sum of those bests / `MAX_HARMONIC_SUM`. Overall
   score is monotone non-decreasing over years by construction.
4. **By datatype** (`aggregate_by_datatype`): same structure but **weights are not applied**
   (asymmetry with overall), and normalisation divides by the harmonic sum of a list of ones of
   the same length (≈ number of contributing datasources), not by `MAX_HARMONIC_SUM`. The
   `datatypeId` comes from the evidence rows, *not* the weights config (weights' `datatypeId` is
   decorative in scoring).
5. **Join policy**: `_aggregate` inner-joins to the weights table on `datasourceId`. Datasources
   in evidence but absent from config weights are **silently dropped** from overall/by-datatype
   (yet still appear in by_datasource).

### Novelty & timeseries (`novelty.py`)
- Group = (disease, target, aggregationType, aggregationValue). Score grid spans
  `first_year - 5` (BACKFILL_YEARS) … `current_year + 1`; scores **forward-filled**.
- **Peak** = year where the score strictly increased. From each peak, novelty decays over
  `window=10` years as `peak_value / (1 + exp(scale·(offset − shift)))`, `scale=2`, `shift=3`
  (config: "long tailed slow decays"). Per year the max over overlapping peaks wins.
- Rows with `year > current_year` (the undated-evidence year) are "undated": year/novelty nulled,
  their score becomes the published `associationScore` (`undated_score`). So **`associationScore`
  includes undated evidence while `timeseries` stops at `current_year`** — two different "current"
  scores in one row.
- `currentNovelty` = novelty at `current_year` (0.0 if none); `evidenceCount` = sum of
  `yearlyEvidenceCount` over all years; `timeseries[]` = (year, associationScore, novelty,
  yearlyEvidenceCount) sorted by year.

### Policy vs domain (association)
| Field/constant | Value | Kind |
|---|---|---|
| datasource `weight` | 0.2/0.5/1.0 per source, config.yaml | **policy**, provenance undocumented |
| `toPropagate` | per datasource (expression_atlas=false) | **policy** |
| `MAX_SCORES` cap | 50 per year per (t,d,src,dt) | **policy**, truncates silently |
| rank-squared weighting | score/rank² | **policy** (domain-neutral discount) |
| `MAX_HARMONIC_SUM` | Σ1..1000 1/i² ≈ 1.6439 | **policy** normaliser, mismatched with 50-cap |
| novelty window/scale/shift | 10 / 2 / 3 | **policy** |
| backfill years | 5 | **policy** |
| `score > 0` filter; undated → current_year+1 | hard | **policy** |
| evidence rows (score, date, source, datatype); EFO ancestors | from providers / disease index | domain |

---

## Part 2 — Dataset contracts

Shorthand **A-ds** = the six association datasets. Assets identical for all six: `output/evidence_*`
(← `input/evidence/*`) + `output/disease` (← `input/disease/`) + weights in `pts/config.yaml`
(policy, no asset). OT reference: `transformers/association/*`, `datamodels/outputs/association_*.py`.

### 2.1 The six association datasets
Shared shape: one row per (diseaseId, targetId, aggregationType, aggregationValue);
`associationScore` (current, undated-inclusive), `evidenceCount`, `timeseries[]`, `currentNovelty`.

| Dataset | aggregationType / Value | Score construction | Grain |
|---|---|---|---|
| `association_overall_direct` | `overall` / `None` | weighted harmonic-of-cummax /MAX_HARMONIC_SUM | (disease,target) |
| `association_overall_indirect` | `overall` / `None` | same, on EFO-propagated evidence | (disease,target) |
| `association_by_datasource_direct` | `datasourceId` / datasourceId | per-source cumulative top-50 harmonic /MAX_HARMONIC_SUM (no weight) | (disease,target,datasource) |
| `association_by_datasource_indirect` | `datasourceId` / datasourceId | same, propagated | ditto; yearlyEvidenceCount Int32 vs Int64 in overall |
| `association_by_datatype_direct` | `datatypeId` / datatypeId | harmonic-of-cummax **unweighted**, / #datasources | (disease,target,datatype) |
| `association_by_datatype_indirect` | `datatypeId` / datatypeId | ditto, propagated | ditto |

Croissant keys: overall → (diseaseId,targetId); by_datasource/by_datatype → (+aggregationValue).

**Semantic issues (sharpest first):**
1. **Weights of unknown provenance.** 0.2/0.5/1.0 hardcoded in config; literature 0.2 vs reactome
   1.0 — a 5× epistemic judgement buried in config.
2. **Silent truncation.** Top-50 cap + rank-squared discount: evidence beyond rank 50 contributes
   ≤ score/2500; nothing marks a capped pair.
3. **Score can never reach 1.0** (normaliser Σ1..1000 vs cap 50) though the model documents [0,1].
4. **Two "current" scores per row.** `associationScore` includes undated evidence (year current+1);
   `timeseries`/`currentNovelty` stop at current_year — contradictions for pairs with undated evidence.
5. **Monotone by construction.** cum_max: scores never decrease; "score decline" unrepresentable.
6. **Indirect ≠ annotated.** Propagated and specific evidence indistinguishable; ancestor scores
   blend their own evidence with everything beneath.
7. **Inner-join drop.** Unweighted datasources vanish from overall/by-datatype but remain in
   by_datasource — inconsistency by omission.
8. **By-datatype ignores weights** while overall applies them — views not reconcilable by construction.
9. **Year policy.** Undated evidence dated `current_year+1` (future); `current_year` is run-time
   wall clock — same inputs, different releases in different years.

### 2.2 `l2g_prediction`
- **Description**: Locus-to-Gene model predictions — credible-set × gene combinations in the region
  plus interpretation statistics. [Genetics]
- **Assets**: `intermediate/l2g_feature_matrix` (given; built by **gentropy** — see gaps above);
  `output/credible_set` (GWAS filter); `etc/model/locus_to_gene_model/{classifier.skops,
  shap_background.parquet,metrics.json}` (present). Training chain (not re-derivable here):
  `input/l2g/otg_gold_standard.json` (**missing**), `intermediate/l2g_{effector_gene_list,
  training_set,train_split,test_split}` (present).
- **OT reference**: `transformers/l2g_predict.py`, `transformers/l2g/{features,model,explain,
  training_set,effector_gene_list,gold_standard,split}.py`; `datamodels/outputs/l2g_prediction.py`.
- **Grain & identity**: one row per (credibleSetId, geneId), both primary keys; geneId → target.
- **Semantics**: matrix filtered to protein-coding genes × GWAS credible sets; 31 ordered features
  (coloc CLPP/H4 maxima + neighbourhoods, distances to sentinel/TSS, VEP, e2g, gene counts, CS
  confidence, trans-pQTL coloc); nulls → locus-mean imputation for gene counts then **0.0 fill**;
  XGBoost scores P(effector); **rows with score ≥ 0.05 kept** (`l2g_threshold`, policy); SHAP per
  feature + base value. Labels: effector gene list = rare-variant evidence score ≥ 0.91 +
  clinical precedence at APPROVAL/PREAPPROVAL + OTG gold standard High/Medium (config overrides
  in `effector_gene_list.py`).
- **Absence & coverage**: no row = below threshold or not protein-coding — threshold applied
  *after* scoring, so "no row" ≠ "score 0". ~3.2M of 61.2M candidate rows survive.
- **Semantic issues**: (a) threshold 0.05 is an unexplained cut on an uncalibrated probability;
  (b) feature order is a hidden contract (`features.py`: sorting silently changes what the
  classifier sees); (c) 0.0-fill conflates "no signal" with "no data" in training and prediction;
  (d) model artifact is a binary blob whose training data is only partly reconstructible (gold
  standard missing); (e) labels are *presumed* effectors (evidence-based), not curated causal
  genes — the positive/negative boundary is effector-list policy (0.91 cutoff).

### 2.3 `credible_set`
- **Description**: 95% credible sets for GWAS and molQTL studies; one row per set with study, lead
  variant, fine-mapping method, confidence, QC flags.
- **Assets**: raw `input/{gwas,molqtl}/*/credible_set` — **missing**; shipped intermediates
  `intermediate/qc/{gwas,molqtl}/*/credible_set`, `intermediate/validated/credible_set` (present);
  annotation inputs `output/{study,variant,target,disease}`.
- **OT reference**: `transformers/credible_set/{set_qc,variant_qc,validation,annotation,confidence,
  flags,rescaling,allele_frequency,trans_qtl,replication,region,identifier,source,cross_set_qc}.py`;
  `datamodels/outputs/credible_set.py`; config step `credible_set` (~19 invalid-QC reasons, `max_span: 1_500_000`).
- **Grain & identity**: one row per credible set, `id` (primary key; source ids validated,
  cross-source duplicates excluded).
- **Semantics**: per-source QC (allowed methods PICS/SuSiE/SuSiE-inf; MHC, chromosome, span,
  lead-variant, duplication checks) → cross-source validation (excluded sets → `excluded/credible_set`)
  → annotation: `confidence` bucket, TRANS_QTL and REPLICATED flags in `qualityControls[]`.
- **Absence & coverage**: excluded sets are *removed*, not flagged (some reasons keep-and-flag,
  e.g. ABNORMAL_PIP explicitly kept); a missing set means exclusion with no release-level ledger.
- **Semantic issues**: (a) exclusion reasons are policy but their per-set application is invisible
  in the output; (b) "95%" is the source's coverage claim re-validated by OT (coverage 0.95, PIP
  tolerance 1e-4) — two coverage semantics; (c) `confidence` is an OT-invented bucket, not a source property.

### 2.4 `credible_set_variant`
- **Description**: variants of the 95% credible sets: association statistics, posterior probability,
  effect allele frequency, rescaled effect size.
- **Assets**: as `credible_set` (raw **missing**); `intermediate/qc/*/credible_set_variant`,
  `intermediate/validated/credible_set_variant`; `output/variant` (gnomAD AF).
- **OT reference**: same `credible_set/` package (`variant_qc`, `rescaling`, `allele_frequency`).
- **Grain & identity**: (credibleSetId, variantId).
- **Semantics**: variant QC (coverage ≥ 0.95, PIP tolerance, duplicates); EAF joined from variant
  index gnomAD frequencies; effect size **rescaled** (rescaledAbsBeta/StandardError/Direction);
  quality flags.
- **Absence & coverage**: orphan variants / sets exceeding 95% coverage excluded; `qualityControls`
  marks residual issues.
- **Semantic issues**: (a) `rescaled*` fields are OT transformations with the method buried in
  `rescaling.py` — easily mistaken for source statistics; (b) EAF is gnomAD population frequency
  grafted onto study-specific variants — cohort mismatch unmarked; (c) `conditionalBeta` vs
  `reportedBeta` coexistence (coloc coalesces) means effect direction depends on the column chosen.

### 2.5 `colocalisation`
- **Description**: GWAS-GWAS and GWAS-molQTL colocalisation via colocPIP and eCAVIAR.
- **Assets**: `output/credible_set` + `output/credible_set_variant` only (themselves from the
  missing raw fine-mapping inputs). No direct raw asset.
- **OT reference**: `pyspark/colocalisation.py` + `colocalisation_utils/{coloc_pip_ecaviar,overlap}.py`;
  `datamodels/outputs/colocalisation.py`. Config priors: `priorc1=priorc2=1e-4`, `priorc12=1e-5`.
- **Grain & identity**: (leftLocusId, rightLocusId). Left always GWAS; right any molecular-trait
  locus or a GWAS locus with a smaller id (dedup rule).
- **Semantics**: for each overlapping credible-set pair sharing ≥1 variant: CLPP (sum of PIP
  products), h3/h4 posteriors (coloc/eCAVIAR formulae with configured priors), `betaRatioSignAverage`,
  `numberColocalisingVariants`. Beta = conditional where given else reported (`overlap.tags`).
- **Absence & coverage**: only overlapping pairs appear; non-colocalising pairs absent, not
  scored-and-rejected — "no row" ≠ "no colocalisation".
- **Semantic issues**: (a) h4 vs h3 is the coloc decision but both posteriors are published with
  **no threshold** — the significance call is left to the consumer; (b) priors 1e-4/1e-5 are policy
  constants with no provenance; (c) left/right asymmetry (GWAS-only left) is a dedup convention,
  not a domain statement about which trait is primary; (d) pairs exist only where variants overlap —
  LD between sets is not modelled.

### 2.6 `target_essentiality`
- **Description**: DepMap CRISPR knockout dependencies in cancer models; gene effects below -1 ≈ dependencies.
- **Assets**: `input/target/gene-essentiality/depmap/{Model,CRISPRInferredCommonEssentials,
  CRISPRGeneEffect,OmicsExpressionTPMLogp1…,OmicsSomaticMutationsMatrixHotspot,…Damaging}.csv`
  (present); `input/ot_curation/mappings/biosystem/depmap_uberon_mapping.csv`; `output/target`.
- **OT reference**: `transformers/gene_essentiality.py`; `datamodels/outputs/target_essentiality.py`.
- **Grain & identity**: one row per targetId (ENSG); nested `depMapEssentiality[]` per tissue,
  `screens[]` per cell line.
- **Semantics**: DepMap matrices melted per model×gene; labels like "AAMP (14)" split to symbols;
  symbols → ENSG via target index (unresolvable dropped; symbols merging to one ENSG combined,
  `isEssential` = max); screens nested by tissue (DepMap→Uberon mapping; unmapped → "other");
  mutation class per screen = damaging else hotspot else none. `keep_only_essentials=false` (26.12
  config) → **all** genes with any screen published.
- **Absence & coverage**: target absent = no DepMap screen with non-null gene effect for any
  resolved symbol; `isEssential` comes from DepMap's common-essentials *list* (source judgement),
  not from the gene-effect values.
- **Semantic issues**: (a) the "-1 = dependency" rule lives only in the croissant description —
  data carries raw effects with no threshold field; (b) `isEssential` (list) and geneEffect
  (continuous) can disagree with no reconciliation; (c) symbol→ENSG merging silently pools screens
  of distinct symbols; (d) tissue "other" mixes unmapped lineages.

### 2.7 `target_prioritisation`
- **Description**: target-specific attributes from the Target Engine project.
- **Assets**: derived almost entirely from outputs: `output/{target,target_tractability,
  target_safety_event,chemical_probe,homology,mouse_phenotype,drug_molecule,drug_mechanism_of_action,
  baseline_expression}` + `input/target_prioritisation/{uniprot_locations.tsv.gz,mouse_pheno_scores.csv}`
  (present).
- **OT reference**: `transformers/target_prioritisation.py` (742 lines);
  `datamodels/outputs/target_prioritisation.py`.
- **Grain & identity**: one row per targetId.
- **Semantics**: 18 feature columns via chained queries: membrane/secreted prediction (UniProt SL
  terms), pocket/ligand/binder flags (tractability buckets), safety-event flag, genetic constraint,
  paralog/mouse-ortholog max identity %, cancer-driver flag, mouse KO score (harmonic rank-squared
  sum of phenotype scores — association machinery reused), chemical-probe flag, max clinical stage
  (MoA+molecule), tissue/cell-type specificity & distribution (baseline expression).
- **Absence & coverage**: nulls where a query found nothing; flags are 0/1 integers, not booleans.
- **Semantic issues**: (a) a **composite index-like dataset**: 18 heterogeneous features with
  per-feature provenance in one grain — no way to tell which caveat applies to which column;
  (b) features re-encode policy (bucket choices, score thresholds) invisibly; (c) `maxClinicalStage`
  as DOUBLE mixes stage semantics with other datasets' string stages; (d) membrane/secreted
  "predictions" are model outputs presented as facts.

### 2.8 `target_safety_event`
- **Description**: safety-related events for targets: assay observations, biosamples, studies, evidence sources.
- **Assets**: `input/target/safety/{adverse_effects.tsv,safety_risks.tsv,secondary_pharmacology.json,
  toxcast.tsv,aopwiki.json}` (present); `output/pharmacogenomics`; `output/target`; `output/disease`.
- **OT reference**: `transformers/target_safety_event.py`; `datamodels/outputs/target_safety_event.py`.
- **Grain & identity**: croissant key (targetId, event, eventId, datasource, literature, url) —
  composite of display fields, not a source id.
- **Semantics**: harmonises six sources (OT adverse-effects curation, safety risks, Brennan
  secondary pharmacology, EPA ToxCast, AOPWiki, ClinPGx-derived) into one schema; event text
  normalised with a large regex stop-word/replacement list; ENSG resolution for symbol-keyed rows;
  obsolete EFO remapping; effects (direction/dosing), biosamples, studies nested.
- **Absence & coverage**: only targets in `output/target` survive; ClinPGx rows get a synthetic
  description prefix ("Genetic variation linked to this safety liability: ").
- **Semantic issues**: (a) **event strings are harmonised by regex surgery** — the stop-word list
  strips risk qualifiers ("increased"/"decreased"…) so direction can be lost in `event` while
  `effects` carries it — two partial truths; (b) six sources with wildly different evidential weight
  share one grain and one `datasource` label; (c) identity is a composite of display fields (event
  text!), so text-normalisation changes silently re-key rows.

### 2.9 `target_tractability`
- **Description**: per-target tractability bucket assessments across small molecule, antibody and other modalities.
- **Assets**: `input/target/tractability/tractability.tsv` (present; IDG family/dtoclass/tdl
  annotations + `*_B{N}_*` bucket columns); `output/target` (ID validation).
- **OT reference**: `transformers/target_tractability.py`; `datamodels/outputs/target_tractability.py`.
- **Grain & identity**: (targetId, modality, category) — modality parsed from column prefix
  (SM/AB/PR/OC), category from column suffix (e.g. "Approved Drug", "Structure with Ligand").
- **Semantics**: TSV unpivoted; bucket cell `true` iff it matches a numeric-1 pattern (`IS_ONE`
  regex); targets not in the target index dropped.
- **Absence & coverage**: every target × bucket combination gets a row (true/false); blank cells → false.
- **Semantic issues**: (a) **bucket semantics (B1..B8 meanings) live in source TSV headers, not in
  the release** — category strings are the only carrier; modality codes undocumented in the dataset;
  (b) `value=false` conflates "assessed negative" with "blank/unknown"; (c) bucket columns carry
  source judgements (IDG druggable-family classification) whose method is external.

### 2.10 `pharmacogenomics`
- **Description**: genetic variants influencing drug response, integrated from ClinPGx.
- **Assets**: `input/pharmacogenetics/{clinpgx_annotation.json.gz,phenotypes.json}` (present);
  `intermediate/ontoma/disease_label_lookup_table.parquet`; `intermediate/chembl_molecule`;
  `output/drug_mechanism_of_action`.
- **OT reference**: `transformers/pharmacogenetics.py`; `datamodels/outputs/pharmacogenomics.py`
  (model declares an int `pharmacogenomicsId` primary key **absent** from the 26.12 parquet — model drift).
- **Grain & identity**: one row per ClinPGx annotation (variant/haplotype × phenotype × drug);
  croissant key is an 11-column composite; internal `_operationalRowId` (sha of joined fields) groups drugs.
- **Semantics**: phenotype text curated via lookup (`phenotypes.json`); unparsable texts dumped to
  `intermediate/pharmacogenetics/unparsed_texts.json`; EFO mapping added; drugs resolved to ChEMBL
  ids, flagged `isDirectTarget` when the drug acts on the annotation's target (via MoA); variant
  annotation struct nested.
- **Absence & coverage**: annotation texts absent from the phenotype lookup are kept but unmapped
  (listed in the unparsed dump — not published); `drugs[]` empty when no ChEMBL match.
- **Semantic issues**: (a) `phenotypeText`/`phenotypeFromSourceId` mix source text with OT EFO
  mapping — mapping confidence unmarked; (b) `isDirectTarget` is an OT inference from MoA, not a
  ClinPGx statement; (c) the hand-maintained phenotype curation lookup silently bounds coverage.

### 2.11 `pharmacovigilance`
- **Description**: significant drug-ADR pairs from FAERS, professional reports only, significance
  by Monte Carlo likelihood ratio test.
- **Assets**: `input/openfda/` (FAERS zips + `blacklisted_events.txt`) — **missing**;
  `output/drug_molecule` (name→ChEMBL matching).
- **OT reference**: `transformers/pharmacovigilance.py`; `datamodels/outputs/pharmacovigilance.py`.
  Config: `montecarlo_permutations: 500`, `montecarlo_percentile: 0.95`.
- **Grain & identity**: (chembl_id, event) — event is a normalised MedDRA preferred-term string
  (lowercased, `^`→`'`); `meddraCode` published but **always empty string**.
- **Semantics**: reports kept only if non-death (`seriousnessdeath == '0'` — death reports
  *excluded*, not mentioned in the description), primary-source qualification 1/2/3 (health
  professionals), primary-suspected drug (`drugcharacterization == '1'`) matched to ChEMBL by
  name; blacklisted events anti-joined; 2×2 contingency per (drug,event) → LLR; per-drug critical
  value from 500 multinomial permutations (seed 0) at the 95th percentile of max-LLR; keep iff
  `llr > critval > 0`.
- **Absence & coverage**: non-significant pairs absent; drugs with no qualifying reports absent;
  name-matching misses silently drop reports.
- **Semantic issues**: (a) **count/LLR are reporting artefacts**: FAERS is voluntary, no exposure
  denominator — "significance" is reporting-frequency significance, not risk; (b) death reports
  excluded by a filter the description doesn't mention; (c) `meddraCode` is a dead column;
  (d) critical value depends on seed 0 and 500 permutations — policy constants deciding which rows exist;
  (e) drug matching by lowercase name join is a fuzzy-identity policy with no confidence field.

### 2.12 `drug_mechanism_of_action`
- **Description**: MoA for ChEMBL drugs and clinical candidates: pharmacological target, mode of action, modality.
- **Assets**: `input/chembl/chembl.tar.gz` (Postgres dump: drug_mechanism, target_dictionary,
  molecule_hierarchy, component_sequences…); `input/drug_mechanism_of_action/{aact_moa,
  literature_moa}/data.parquet` (present); `output/{target,clinical_report}`; `intermediate/chembl_molecule`.
- **OT reference**: `transformers/drug_mechanism_of_action.py`, `drug_mechanism_of_action_candidates.py`,
  `clinical_mira/{moa,moa_literature}.py`; `datamodels/outputs/drug_mechanism_of_action.py`.
  Config: `release_min_confidence: 0.80`, `report_min_confidence: 0.70`, `link_share: 0.8`,
  `class_level_genes: 20`, `suggestion_min_confidence: 0.80`; stage exclusions per source
  (aact/literature: APPROVAL excluded unless drug type is Antibody/ADC/Enzyme/Oligonucleotide/Protein).
- **Grain & identity**: one row per mechanism (`mechanismOfAction` string) with `chemblIds[]`,
  `targets[]`, `actionType`, `references[]`, `curation` (manual/electronic).
- **Semantics**: ChEMBL mechanisms joined to targets via component sequences → ENSG; trial-text
  (AACT) and literature (LLM-extracted) candidate mechanisms appended when the drug has **no**
  ChEMBL mechanism (`new_moa`) and confidence ≥ 0.80; parent ChEMBL ids added; class-level genes
  collapsed above 20 targets.
- **Absence & coverage**: candidates below confidence thresholds dropped (to
  `intermediate/drug_mechanism_of_action_{candidates,chembl_report}`, not published); drugs with no
  mechanism of any kind absent.
- **Semantic issues**: (a) **three evidential regimes in one grain** (curated ChEMBL, LLM-extracted
  trial MoA, literature MoA) distinguished only by `references`/`curation`, with publication-gating
  confidence thresholds (0.8/0.7) invisible in the release; (b) `targets[]` mixes single-gene and
  class-level (≥20-gene collapse) semantics; (c) the stage-exemption list is policy with no domain
  rationale in the release; (d) LLM extraction quality is assumed by the confidence it assigns itself.

### 2.13 `clinical_indication`
- **Description**: approved/investigational indications; max clinical stage per drug-disease pair.
- **Assets**: `output/clinical_report` only (derived; assets under 2.14).
- **OT reference**: `transformers/clinical_indication.py`, `clinical_mira/datasets.py`;
  `datamodels/outputs/clinical_indication.py`. Config excludes reports flagged `PHASE_IV_NOT_APPROVED`,
  `INDIRECT_PRIMARY_PURPOSE`, `OBSERVATIONAL_STUDY`.
- **Grain & identity**: one row per (drug, disease); `id` = sha2_256(drugId|diseaseId) —
  **OT-invented hash**, not a source key; `clinicalReportIds[]` collected.
- **Semantics**: reports exploded to drug×disease; only `FULLY_MAPPED` entity links kept; stage per
  report mapped to a rank (WITHDRAWAL=1 … UNKNOWN=13, lower = more advanced); per pair the **min
  rank** wins → `maxClinicalStage`; excluded reports → `excluded/clinical_indication_failed_report`.
- **Absence & coverage**: pairs whose reports all fail QC/mapping absent; `maxClinicalStage` can be
  WITHDRAWAL — withdrawal counts as the most advanced state (rank 1).
- **Semantic issues**: (a) **`maxClinicalStage` = minimum rank** is a semantic inversion consumers
  will misread (withdrawn drugs look "most advanced"); (b) hash id gives no stability guarantee if
  drug/disease ids change; (c) QC exclusion list is policy applied upstream — caveats inherited silently;
  (d) UNKNOWN ranked below PRECLINICAL biases "max stage" toward known states.

### 2.14 `clinical_report`
- **Description**: clinical trial & regulatory reports from multiple sources: metadata, drugs, diseases, side effects, outcomes.
- **Assets** (present unless noted): `input/clinical_report/{ttd.txt,ema_medicines.xlsx,aact.zip,
  pmda.pdf,drugs_at_fda.json.zip,chembl_mapping.parquet,aact_trial_extraction_v2,aact_stop_reasons,
  aact_drug_entities,mining_drug_entities,mining_disease_entities}`; `input/chembl/chembl.tar.gz`;
  `input/ot_curation/clinical/{ttd,chembl,ema}` corrections; `output/disease`; `intermediate/chembl_molecule`.
- **OT reference**: `transformers/clinical_report.py` (834 lines) + `clinical_mira/` package
  (providers aact/chembl/fda, mining, ner, trial_links, ttd_curation, indication_corrections);
  `datamodels/outputs/clinical_report.py`. Config: `min_link_confidence: 0.8`.
- **Grain & identity**: one row per report (`id`); `origin`/`source`/`provider` say where it came
  from (TTD, EMA, AACT/ClinicalTrials, ChEMBL, FDA, mining).
- **Semantics**: per-provider extractors harmonise into one schema; drug/disease entities linked
  with confidence (links < 0.8 dropped); NER/mining extracts additional links; curation corrections
  applied (TTD stage downgrades, link/indication corrections); stop-reason categorisation;
  `qualityControls[]` flags consumed downstream by clinical_indication/clinical_target.
- **Absence & coverage**: low-confidence links dropped (not flagged); reports with no mapped drug
  or disease still published with empty arrays; `trialStartDate` nullable.
- **Semantic issues**: (a) **six providers with different report semantics** (regulatory dossier vs
  trial registry vs mined abstract) share one grain — `clinicalStage` means different things per `origin`;
  (b) `qualityControls` is the only caveat carrier and its vocabulary is consumed by *other*
  datasets' filters — cross-dataset policy coupling; (c) mining links carry an LLM/NER confidence
  that is a policy threshold (0.8); (d) stop-reason categories are OT classifications of free text.

### 2.15 `clinical_target`
- **Description**: target-drug associations from clinical reports: max clinical stage and diseases per target-drug pair.
- **Assets**: `output/clinical_report` + `output/drug_mechanism_of_action` (both derived).
- **OT reference**: `transformers/clinical_target.py`; `datamodels/outputs/clinical_target.py`.
  Same QC exclusion list as clinical_indication.
- **Grain & identity**: one row per (drugId, targetId); `id` = sha2_256(drugId+targetId) —
  concatenated **without separator** (OT-invented again).
- **Semantics**: QC-filtered reports exploded to drugs×diseases; drug→target links come **only**
  from MoA (`moa_lut`: chemblIds × targets); per pair unique diseases and report ids collected;
  `maxClinicalStage` = the **drug's** min-rank stage across all its reports (drug-level, not
  pair-level), joined back per drug.
- **Absence & coverage**: drugs with no MoA target absent (no report alone creates a row); a code
  TODO notes phase IV/withdrawal should count as approval — currently WITHDRAWAL ranks 1.
- **Semantic issues**: (a) `maxClinicalStage` is drug-level, not target-pair-level — a target linked
  to an approved drug inherits "approved" even if its own trials are phase 1; (b) target attribution
  depends entirely on MoA quality (2.12 issues); (c) stage-rank inversion repeats; (d) hash id
  without separator risks ambiguity in principle ("AB"+"C" vs "A"+"BC").

---

## Cross-cutting observations for the ekatlas re-imagining
1. **Policy is scattered**: weights, caps, thresholds, priors, QC lists live in `config.yaml`,
   regex constants and module constants — never as declared artefacts; most have no provenance.
2. **Composite grains hide mixed caveats**: target_prioritisation (18 features), target_safety_event
   (6 sources), clinical_report (6 providers), drug_mechanism_of_action (3 evidential regimes) each
   violate "one row = one domain concept with one caveat set".
3. **Invented identity**: sha2_256 composite ids, composite display keys, dead columns (meddraCode),
   model drift (pharmacogenomicsId) — identity needs explicit declaration per dataset.
4. **Silent truncation/exclusion** is the dominant absence pattern (top-50 cap, 0.05 L2G threshold,
   0.8 link confidence, inner-join weight drop, QC exclusions): the graph should publish exclusion
   ledgers, not just survivors.
5. **Derivation chains cross tool boundaries** (gentropy builds the L2G feature matrix; pyspark
   builds colocalisation; polars builds the rest) — faithful re-derivation must name each external
   step or accept `intermediate/` assets as given.
