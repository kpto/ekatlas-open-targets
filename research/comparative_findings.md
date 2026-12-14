# Comparative findings — the otp-26.12 re-derivation vs the published release

Study artifact of the ekatlas re-imagining (design record `graph/START-HERE.md`; final build
268,045,941 nodes / 46 components / 141,291,859 edges, all gates green). Sources: the iteration
ledger (`graph/journal/events/` — 26 finding events F-1…F-26 plus proposals/revisions),
`research/coverage_matrix.md`, the five dataset-family contracts, `graph/START-HERE.md`. Where the
ledger and a contract disagree, the ledger wins (it recorded measurements). Citations are journal
event ids (the short hashes in the event filenames).

## 1. Purpose & method

This study re-derives the Open Targets 26.12 release as an ekatlas knowledge graph under five ground
rules: the assets are the pinned primary inputs (`source/input/`) and the consortium's computed
intermediates (`source/intermediate/`), and the published release is never an asset — a release
cannot be reproduced by referencing itself (`7dd3c369`); adapters decode only, preserving grain,
identity and absence, so every filtering, join, identity mapping and aggregation is a declared
relation, stage or step visible in the plan; every threshold is declared where it is compared, with
its direction (minimum or maximum) stated; every shortfall against the published release is stated
in the binding that carries it. The diff method is per-slice duckdb verification of declared outputs
against the release's own parquets — set comparisons, per-column EXCEPT queries, and duckdb
simulations of declared semantics (`978d9105`, `5dd04986`, `68683046`, `2254886d`) — with build
counts (meta_graph / bindings) against published counts (croissant.json, reference-only), over a
release first mapped as three layers: 64 published parquets, 20 input directories (60 GB),
machine-readable metadata (`7dfb2c90`).

## 2. The exposure catalog

Semantic issues grouped by class. Each row: the release's behavior, where it was measured
(dataset + numbers), the journal event, and what the ekatlas declaration forces instead.

### 2.1 Invented identity

| Release behavior | Measured where | Event | Declaration forces instead |
|---|---|---|---|
| Evidence `id` = sha1 over per-source field lists that include human labels (`diseaseFromSource`), citation lists (`literature`) and array order (reactome); field order load-bearing; nulls hash as the literal `null` | declared-key collisions: eva 1,029, cosmic 6,665, cbio 460, uniprot 27; uniprot_literature 60 collision groups | `9e02ad61`, `db097d46`, `d00d8086` | Identities are declared compositions with measured collision counts stated as limitations; sha1-over-labels never reproduced |
| `variantId` invented from coordinates `{chrom}_{pos}_{ref}_{alt}`; >300 chars collapses to `OTVAR_{chrom}_{pos}_{md5}`; the pre-hash id leaks across the hash boundary via the `protvar` dbXref | variant 8,519,647 declared vs 8,518,109 published (+1,538) | `34bff026`, `91b2f4e0` | `variant_index` declares the coordinate composition, caveated as a coordinate key — not rsID, not HGVS |
| Disease namespace resolved by label-collision merge under a hidden priority table (mondo<efo<oba<orphanet<hp<other); only 164 of 48,049 live terms superseded by labels — the xref-equivalence pass carries ~1,597; equal-rank tie-breaks left to sort stability | 57,990 CLASS nodes → 46,288 published; declared 46,278 | `c012e9be`, `c0b95193` | Priority table declared as a relation operation; CURIE tie-break stated; the divergence is quantified, not hidden |
| Two xref hierarchy guards read the link graph and are undeclared, diverging the namespace by exactly 10 terms | published 46,288 ⊋ declared 46,278; 9 ancestor-guarded pairs + 1 measurement pair (EFO_0803536, under a 25,456-term branch) | `5dd04986` | Declared shortfall: published ⊆ declared, 0 false claims; the guards named as outside the resolution's field of view |
| `enhancer_to_gene.intervalId` = MD5 over 6 fields; repeats 2,246× in the published data; the key omits the gene symbol | 49,621,622 declared vs 48,799,585 published; declared composition measured unique (0 repeats) | `56dc0c19` | Composed unique key with the symbol-ambiguity caveat stated; superset declared, not reconciled by hash |
| `interactionId` = xxhash64 over key columns (top bit cleared); the released interaction table has no primary key; interaction_evidence carries a PK the sources do not state | 11,613,440 vs 12,067,375; STRING pair sets agree (0 disagreements verified) | `c11135a0` | Declared composition keys with measured uniqueness; no hash surrogates |
| Study identity from filenames: crispr_screen `studyId` = filename minus `.csv.gz`; rE2G `studyId` = ENCFF file accession parsed from the filename; `pmid` hardcoded `38014075` | 479,513 rows over 45 hit-list files | `f7cdde44`, `56dc0c19` | Filename-positional identity declared as a composition with the positional caveat stated (the re2g precedent made the stream declarable) |
| Released grains measurably collide where the sources do not: baseline_expression's 6-field identity — GTEx 58,988 + PRIDE 8,030 rows share a released key because several source labels map to one biosample id | 83,628,728 declared rows; the 8-column composition (with both labels) measured unique | `df99ca06`, `e9780a1a` | Label-bearing identity justified by the measured collision; source heterogeneity projected explicitly (typed `CAST(NULL)` absences) |
| Hash/label ids where no source key exists: clinical_indication `id` = sha2_256(drugId\|diseaseId); clinical_target sha2_256 without separator; clingen `studyId` = expert-panel name; PanelApp disease label falls back to the panel name when parsing fails | clinical family declared: report 298,982, indication 52,161, target 10,759 | `66a58da6` | Provider-and-key compositions declared; "no hash surrogates; source's own keys where stated" is the identity policy |

### 2.2 Policy living in code/config, absent from the release

| Policy (value) | Measured where | Event | Declaration forces instead |
|---|---|---|---|
| Ontology coalescing priority table mondo(1)<efo(2)<oba(3)<orphanet(4)<hp(100)<other(99) decides every collision survivor; appears in no release doc; HP loses every collision | 164 label collisions decided; 46,288 published terms | `c012e9be`, `c0b95193` | The table is a declared relation operation with its tie-break (CURIE order) stated |
| xref fan-out cap 40 — a shared xref held by >40 terms is a hub, not an identity; merge prefixes efo/mondo/hp/orphanet/oba only; measurement-branch guard at EFO_0001444 | declared build 46,278 terms; 10-term divergence vs published | `c012e9be`, `5dd04986` | Cap declared as a value with direction; merge scope and guard stated |
| Datasource weights 0.2/0.5/1.0 in config, no documented derivation — a 5× epistemic judgement (literature 0.2 vs reactome 1.0) | association scored over 2 of ~20 datasources; declared weights 1.0/1.0 for the two scored sources | `e2061830` | Every weight declared with its direction (higher = stronger) at the relation that applies it |
| Top-50 cap + rank-squared weighting + MAX_HARMONIC_SUM ≈ 1.6439 (Σ_{1..1000} 1/i²) assumes 1000 contributors — a perfect pair reaches ≈0.989, never the documented upper bound 1.0 | measured over the published overall scores | `ebda57b5` | Cap declared as a maximum; normaliser declared as a constant; the mismatch stated, not papered over |
| Score floors 0.01/0.5/1.0: clingen maps Refuted/Disputed/No-Known-Relationship to 0.01 — the same footing as Limited (weak evidence); orphanet "Not yet assessed" → 0.5 (367 rows); reactome/cancer_biomarkers constant 1.0 | clingen 3,733 vs 4,106; orphanet 8,503 vs 6,784 | `4b3bc3e8`, `db097d46` | Scores stay the sources' own fields; each release score policy declared non-reproduced, per constant |
| `is_drug` = 4-way OR in code (drugbank xref OR clinical report OR MoA OR chemical probe); the release description lists different criteria; neither is machine-checkable | 16,037 declared vs 19,402 published (3 of 4 criteria implemented) | `c9698e77` | Each criterion declared separately; the prose-vs-code divergence stated as a limitation |
| WITHDRAWAL→APPROVAL folding + stage-rank table (WITHDRAWAL=1 … UNKNOWN=13, min-rank wins) — a withdrawn drug reads as most advanced; asymmetric parent/child roll-up | clinical_indication 52,161; clinical_target 10,759 vs 17,280 | `c9698e77`, `f8287f3e`, `66a58da6` | Stage policy declared as shortfall (the staged assets state no policy); the inversion is not reproduced |
| QC blocklists + link thresholds: clinical-report QC exclusions, 0.8 link-confidence, FDA row filter; MoA gates 0.80/0.70 confidence, link-share 0.8, class-level collapse at 20 targets | the pinned MoA intermediate keeps 4,266 of 10,890 candidates; the gate is visible only in the kept view | `66a58da6`, `3f481aef` | Gate stated as non-re-derived; candidates published ungated with the gate's position declared |
| Score rescalings: intogen q-value log10 rescale (q=0.1→0.25, floor 0.25); IMPC PhenoDigm/100 + `score_cutoff=41` on a 0–100 scale; expression_atlas unstated 0.05 ceiling + [62,100] percentile floor; null p-value → score 1.0 | EVA states no score column at all; IMPC scores 0–100 with no direction stated | `e2061830`, `9e02ad61`, `db097d46` | Rescale constants declared with direction where declared; elsewhere explicitly not restated |
| Descendant-propagation enrichment: gene_sets' "annotated to the term or any descendant" exists in no input | 20,074 sets vs 24,439 published | `f8287f3e` | Enrichment policy declared absent from the inputs; source-stated memberships published instead |
| Enhancer score bounds [0.6, 1.0] closed-interval selection — no justification stated anywhere | +822,037 superset over published (49,621,622 vs 48,799,585) | `56dc0c19` | Bounds declared as a closed-interval value operation with the selection visible in the plan |
| l2g 0.05 survival cut on an uncalibrated probability; colocalisation priors 1e-4/1e-5 with CLPP/h3/h4 posteriors and no significance threshold | 61,590,763 candidate pairs vs 3,897,376 published scored rows | `1e79c922` | Thresholds declared as policy shortfalls; "no row" ≠ "score 0" stated |
| Novelty/timeseries policy (undated→current_year+1, window 10/scale 2/shift 3) | scored evidence carries no dates (IntOGen states no date column; G2P's review-date backs no declared relation) | `2254886d` | Nothing to consume: novelty declared out of scope; no timeseries faked |
| Target scope stated as a name list (seq_region name ∈ 1–22,X,Y,MT) — but the same names exist under GRCh37/NCBI36/35/34; the dump's own coord_system table states cs 4 = chromosome/GRCh38 | genes: cs 4 = 78,733, cs 3 patches = 7,678, LRG = 1,324 | `f72ebfec` | Canonical-chromosome scope declared as a derived relation from the dump's own coord_system — a coordinate-system property, not a name filter |

### 2.3 Meaning that exists only in prose — or contradicts the data

| Where the meaning lives | Measured where | Event | Declaration forces instead |
|---|---|---|---|
| `variantDescription` — generated English prose with broken grammar ("Intergenic variant no gene in window") | variant 8,519,647; VEP/predictor annotation not re-derivable | `34bff026` | The variant record carries stated coordinate identity + declared annotation properties; prose is not a field contract |
| `qualityControls` prose strings — the only caveat carrier, and its vocabulary is consumed by *other* datasets' filters (cross-dataset policy coupling) | study QC; clinical-report flags consumed by clinical_indication/target | `66a58da6` | Caveats are stated limitations on the declaration that carries them, not sentences read by downstream filters |
| The stale "potential drug target … reviewed protein product" target description — no such filter exists; the dataset is every Ensembl gene on canonical chromosomes | target 78,733 exact | `f72ebfec` | The target record's Meaning states what it is: the platform's gene namespace, candidacy anchor — no filter claim |
| `disease.ontology.leaf` is dead — computed after `fill_null([])`, verified 46,288/46,288 False | disease namespace 46,288 | `c0b95193` | No field is declared unless the declaration states what it asserts |
| UniProt `targetModulation` constant on every row | uniprot evidence 39,844 declared | `9e02ad61` | A constant field is stated as a constant; no per-row meaning is invented |
| IntOGen `numberMutatedSamples` = `numberSamplesTested` = cohort size on all 4,223 published rows — the field name promises a quantity the pipeline never computes | evidence_intogen 4,478 declared vs 4,223 | `d00d8086` | The SAMPLES/TOTAL_SAMPLES meaning collision is stated as a limitation on the source relation |
| GAF column 4 states GO relation terms (`enables`, `NOT|…`), not GAF qualifiers — measured | gene_sets GO third: 828,740 rows, 1,289 `NOT|` excluded | `f8287f3e` | The positional identity says so: the relation declares what column 4 states |
| Orphanet `alleleOrigins` hardcoded germline+somatic on all 6,784 rows — contradicts the source, whose somatic association type is excluded | orphanet 8,503 vs 6,784 | `4b3bc3e8` | The source's own fields are preserved; the invented constant is declared non-reproduced |
| "HPO subset" name covers 10+ embedded ontologies (HP 19,894; UBERON 5,642; GO 2,443; CHEBI 1,966; CL 1,187; PATO 571; PR 321; MPATH 75; NBO 64; HsapDv 16) | disease_hpo 32,180 exact | `6e51b113` | Name-vs-content divergence stated; the record's scope is what the asset states |
| Blanket direction fields: `directionOnTrait='risk'` (cancer_gene_census, intogen), `'protect'` (clinical_precedence), `directionOnTarget='LoF'` asserted on every IMPC row including knock-ins and point mutations | IMPC 5,219,733 declared; census 82,074 | `9e02ad61` | No record carries a direction no source states; the blanket policy is declared non-reproduced |
| Dead/contradictory columns: `meddraCode` always empty; literature_entity_lut `pmid` described as "EPMCID" but holds PubMed ids; rE2G files named `.bed.gz` are headered TSVs — format identity exists only in the reader code | pharmacovigilance; literature LUT; 49,621,622 enhancer rows | `56dc0c19` | Adapters decode what files state; a column is declared with the meaning its content carries |
| DepMap "-1 = dependency" rule lives only in the croissant description; tractability bucket meanings (B1..B8, SM/AB/PR/OC codes) live only in column headers | essentiality 18,421 vs 18,453; tractability 528,332 exact | `741c85ce` | The coding policy is stated (or declared not applied); bucket semantics are not carried as bare codes |

### 2.4 Inconsistent absence handling

| Release behavior | Measured where | Event | Declaration forces instead |
|---|---|---|---|
| No single absence convention: `[]` vs null vs row-exclusion vs tombstone-less drops vs donated synonyms — disease keeps `[]` never null, biosample lists normalised to `[]`, excluded rows vanish with no release-level ledger | all families; exclusion lists (`excluded/study`, `excluded/evidence/*`, `excluded/interaction`) are unpublished byproducts | `4b3bc3e8` | A missing value is a design decision stated at the declaration; exclusion ledgers, not silent survivors |
| `excluded/` directories never shipped: clingen routes 104 invalid + 98 unresolved-disease + 6 unresolved-target rows there; every evidence source has one; failed rows are invisible to any consumer of `output/` alone | clingen 3,733 stated vs 4,106 published | `4b3bc3e8` | The slice states the file's rows as-is; the shortfall position (what the release dropped) is stated in the binding |
| l2g feature matrix: 31 features, zero nulls — 0.0-fill conflates absent signal with absent data; feature order is a hidden contract the mirror does not state | 61,590,763 candidate pairs | `1e79c922` | The feature universe is declared as stated; the imputation policy is declared non-re-derived |
| The crispr_screen funnel 479,513 → 30,237 Positive/Negative-Hit → 18,711 in the 23 curated studies → 23,495 after multi-disease expansion → 21,631 published — visible nowhere in the release | 45 pinned hit-list files | `f7cdde44` | Every hit call the files state is published as-is; each release step is quantified in the binding's limitations |
| Missing p-value ⇒ maximum score: expression_atlas null/NaN resourceScore makes the product null and the row scores 1.0 — absence of statistics promoted to the strongest evidence | 242,545 declared vs 238,857 published | `db097d46` | Declared non-reproduced; a blank score is not a zero and is not counted as support |
| PanelApp red genes dropped entirely — 8,807 red rows become silence, not counter-evidence | genomics_england 31,665 vs 43,053 published | `9e02ad61` | The source's tiers are stated; the release's drop is declared, not inherited |
| "No row" ≠ "score 0": the l2g cut is applied *after* scoring (below cut OR outside the protein-coding universe); colocalisation pairs exist only where variants overlap — non-colocalising pairs are absent, not scored-and-rejected | l2g 3,897,376; colocalisation 312,369,386 | `1e79c922` | Coverage limitations state what absence means per relation |
| Fabricated values standing in for absence: gene_burden p=0 replaced by the smallest positive p (resourceScore is not the reported value); `distanceToTss=0` conflates "interval at the TSS" with "interval typed promoter"; the biosample mapping's `confidence` column (High/Good) is ignored | gene_burden 9,027,551; enhancer 49,621,622 | `9e02ad61`, `56dc0c19` | Source-stated values preserved; substitutions declared, never silent |
| Orphanet: 76 no-Ensembl-xref associations dropped with no record of the loss; mouse→human identity chains resolve ambiguity by inner-join dropout (unmapped genes vanish) | orphanet 8,503 vs 6,784 | `4b3bc3e8` | Drops are declared shortfalls with counts, not silent join outcomes |

### 2.5 Mixed provenance, undeclared

| Release behavior | Measured where | Event | Declaration forces instead |
|---|---|---|---|
| `input/` mixes raw provider data with staging-DAG computation results, undeclared: every raw asset `study` needs is a staging output `fetch_input.sh` never fetched; the l2g feature matrix is built by gentropy (external tool), not pts; the w2v model (a pipeline-generated intermediate) ships as an input | study 3,969,781; supplement fetch log: credentials-blocked staging paths, private buckets, size-skips (gpn_star ~115 GB, Europe PMC 161 GB, openfda 100 GB+) | `c6055baa`, `c3a5fa69`, `1e79c922` | An asset is a pinned input/intermediate taken as given, named per member; staging reconstruction is declared out of scope, not passed off as sourcing |
| Post-validation annotation layers invisible in the intermediates: credible_set confidence gains 4 published buckets (null throughout the pinned index), `qualityControls` gains REPLICATED (4,232,162) + TRANS_QTL (17,665), 35,042,254 rescaled effect-size values and 15,657,226 gnomAD EAF fills are computed downstream of the validated data | credible_set 5,985,854 + credible_set_variant 141,221,750 — referentially exact (id sets identical, 0 orphans both ways) | `68683046` | The annotation layer is declared as non-re-run downstream policy rather than faked; the exact part is asserted at full volume |
| baseline_expression: upstream aggregation lineage invisible (raw inputs absent from the intermediates' own provenance); identifier-validation exclusions +338,698 not restated; curated parent-mapping files not shipped; PRIDE targetIds remain source accessions (0/542,022 ENSG) | 83,628,728 declared vs 83,290,030 published | `df99ca06` | The six intermediates are the given assets; the projection makes their heterogeneity explicit in the plan instead of hiding it in a union |
| "Raw" inputs that are already interpretations: the EVA input is an OT/EVA harmonised export (Ensembl/SO/MONDO mapped upstream, unauditable from the pinned inputs); reactome evidence is OT's own curated export (double curation); cancer_biomarkers ships 2018 associations against 2026 sources; COSMIC is a 2022 archive presented as current | eva 4,219,185; cbio 1,441; census 82,074 | `9e02ad61`, `db097d46` | The asset's own provenance is stated in the source relation's Meaning; the interpretation layer is not presented as raw |
| drug_mechanism_of_action: three evidential regimes (curated ChEMBL, LLM-extracted trial MoA, literature MoA) in one grain; the gate is visible only in the kept view; confidence is self-assessed by the extractor | 10,890 ungated candidates vs 8,526 published; pinned intermediate keeps 4,266 of 10,890 | `3f481aef` | The regimes and the gate are declared; candidates are published with the gate's position stated |
| intact/reactome/signor are `source_database` labels inside one IntAct export (null scores as stated), presented as separate sources; the UniProt id-mapping (269,923 Ensembl rows; 4,513 multi-mapping accessions) was checked but NOT declared | interaction 11,613,440; 180 statements / 309 entries dropped by a declared `drop_null` | `c11135a0` | Records keep source-native identity; the release's resolution is stated as a binding shortfall |
| The variant annotation layer is structurally unreachable: protein_function_predictions is LOAD DATA-escaped with per-row gzip-encoded VEP uint16 matrices keyed by translation_md5; AlphaMissense covers 1,134,571/8,519,647 (13.3%) with 557,494 canonical/isoform score conflicts | variant 8,519,647 | `c553d8eb` | Canonical precedence declared and verified (2,000 samples); raw score carried; the release's VEP-rank tie-break and [-1,1] min-max declared non-reproduced |

### 2.6 Shape surprises

| Release behavior | Measured where | Event | Declaration forces instead |
|---|---|---|---|
| Indirect associations propagate UPWARD: evidence about a disease scores that disease's ANCESTORS (is_a only, reflexive, full transitive closure, no depth limit) — verified: all direct pairs ⊆ indirect, and the 25,287 pairs indirect adds confirm the gained disease is an ancestor of the directly-evidenced one | association_overall_direct 4,367,603 vs indirect 11,684,065 published; declared 6,472 + 60,732 edges | `2254886d` | The closure is a declared relation (upward, is_a, coalesced-scoped); direct and indirect are two fulfilments of one edge kind, bound separately, never merged |
| Asymmetric interaction duplication: IntAct/Reactome/Signor pairs are duplicated in reverse, STRING pairs are not — counting "interactions" double-counts one family | 11,613,440 vs 12,067,375; STRING pair sets agree, 0 disagreements | `c11135a0` | Direction is stated, not resolved; no reverse duplication is silently introduced |
| Per-provider grain mixing in clinical_report: six providers with different report semantics (regulatory dossier vs trial registry vs mined abstract) share one grain; `clinicalStage` means different things per `origin` | 3 of 6 providers declared: TTD 30,314 + FDA 29,460 + AACT text 239,208 = 298,982 vs 237,073 published; EMA/PMDA/AACT-registry unreadable | `66a58da6`, `6d4cee8f` | Provider grain mixing is stated, not hidden; unreadable providers are declared skips with reasons |
| target_prioritisation: the published 78,733 per-target rows are not re-derivable — the inputs (28 weighted MP terms + 568 UniProt SL terms = 596 reference entries) carry no target keys, and the 18-feature composite is policy | 596 declared vs 78,733 published | `741c85ce` | The composite is declared non-re-derivable; the reference entries are published at their own grain |
| l2g_prediction: 61,590,763 candidate pairs vs 3,897,376 published scored rows — P(effector), SHAP attributions and the 0.05 cut are model-execution steps outside declaration; labels are PRESUMED effectors (0.91 rare-variant cut + clinical precedence + OTG gold standard), not curated causal genes; effector diseases span 8 unresolved ontologies | l2g feature matrix (given asset) | `1e79c922` | The candidate universe is declared as stated; model execution is a declared shortfall, not faked |
| mouse_phenotype: declared at model grain (67,242) vs the published finer per-term grain (187,694); the three-hop MGI→mouse-Ensembl→HGNC→human-Ensembl join is a policy, not a curation | mouse_phenotype 67,242 vs 187,694 | `f79f0d2b` | The finer grain is declared as shortfall; the join policy is stated, not re-derived |
| pharmacogenomics: 41,684 declared vs 33,485 published — the release's variant-identity explosion + phenotype-text replacement are not reproduced; 4,879 drug mentions resolve to no accession under the declared case-folded exact-match policy (the release's LUT carries 214 multi-molecule names) | pharmacogenomics 41,684 vs 33,485 | `3f481aef` | A declared grain difference; misses stated as limitations |
| chemical_probe: the release's 17 multi-row probes are UniProt fan-out a 1:1 catalogue cannot re-derive; the release's symbol→UniProt→target path differs from the declared symbol→ENSG path | 1,244 pairs vs 1,265 rows / 1,248 probes | `f8287f3e` | The resolution path is declared; the fan-out is a stated shortfall |
| disease_phenotype: the released join drops 116k ORPHA-file annotations on an ORPHA-vs-`Orphanet:` xref spelling mismatch — published rows are OMIM/DECIPHER only; donated obsolete xrefs fan out | 144,654 vs 168,445 published | `6e51b113` | The shortfall is declared with its cause; the join is a declared relation, not inherited behaviour |

## 3. The divergence ledger

Per family: verdict, count pair, and the one-line semantic reason (condensed from
`research/coverage_matrix.md`; declared counts are the graph's own build, published counts
reference-only).

### Entities and namespaces

| dataset | published | declared | verdict | reason |
|---|---|---|---|---|
| target | 78,733 | 78,733 | **exact** | canonical-chromosome Ensembl universe; scope is a coord_system property (`f72ebfec`) |
| disease | 46,288 | 46,278 | **subset** | 10-term gap: two hierarchy guards read the link graph, outside the resolution's view; published ⊆ declared (`5dd04986`) |
| variant | 8,518,109 | 8,519,647 | **superset** | +1,538: release inclusion validation not re-run; VEP/predictor annotation absent (`91b2f4e0`) |
| transcript | 644,292 | 644,292 | **exact** | ENST index over the declared gene universe |
| drug_molecule | 19,402 | 16,037 | **subset** | 3 of 4 code criteria; prose-vs-code is_drug divergence (`c9698e77`) |
| biosample | 35,594 | 35,594 | **exact** | ranked uberon→efo→CL merge, cell-root scoping declared |
| disease_hpo | 32,180 | 32,180 | **exact** | name-vs-content divergence stated (`6e51b113`) |
| disease_phenotype | 168,445 | 144,654 | **subset** | donated obsolete xrefs + ORPHA/`Orphanet:` spelling mismatch, 116k rows (`6e51b113`) |
| homology | 3,817,240 | 3,817,240 | **exact** | 13-species whitelist substantive; symbol invention not reproduced (`6e51b113`) |
| mouse_phenotype | 187,694 | 67,242 | **grain** | model grain declared; per-term grain unreachable (.rpt readers fail) (`f79f0d2b`) |
| study | 3,969,781 | — | **blocked** | staging outputs behind GCP auth (`c6055baa`) |

### Ontologies and annotations

| dataset | published | declared | verdict | reason |
|---|---|---|---|---|
| so | 2,620 | 2,620 | **exact** | SO_/SO: CURIE dialect declared, not rewritten |
| go | 48,340 | 48,340 | **exact** | OBO stanza decoder; obsolete kept as the release keeps |
| reactome | 2,889 | 2,889 | **exact** | +2,905 stated parent→child edges; transitive closure not derived |
| gene_sets | 24,439 | 20,074 | **subset** | ChEMBL third blocked (pg_dump, `7b106f49`); propagation policy absent from inputs (`f8287f3e`) |
| target_essentiality | 18,453 | 18,421 | **subset** | 13 unresolvable DepMap labels |
| target_tractability | 528,332 | 528,332 | **exact** | 11 off-canon genes = the release's drops, set equality verified (`741c85ce`) |
| target_safety_event | 4,387 | 3,155 | **subset** | harmonisation/dedup + ClinPGx integration shortfalls |
| target_prioritisation | 78,733 | 596 | **grain** | inputs carry no target keys; 18-feature composite non-re-derivable (`741c85ce`) |
| enhancer_to_gene | 48,799,585 | 49,621,622 | **superset** | +822,037 release exclusions not restated; release MD5 id repeats 2,246× (`56dc0c19`) |
| baseline_expression | 83,290,030 | 83,628,728 | **superset** | +338,698 identifier-validation exclusions; released 6-field grain collides (`df99ca06`) |

### Evidence streams

| dataset | published | declared | verdict | reason |
|---|---|---|---|---|
| evidence_intogen | 4,223 | 4,478 | **superset** | mappings not re-run; SAMPLES/TOTAL_SAMPLES meaning collision stated (`d00d8086`) |
| evidence_gene2phenotype | 4,905 | 3,856 | **subset** | distinct g2p entries; release's label lookup not SQL-reproducible (`ebda57b5`) |
| evidence_eva | 3,670,754 | 4,219,185 | **superset** | no score column in source; release scoring not restated (`9e02ad61`) |
| evidence_eva_somatic | 8,875 | 9,611 | **superset** | the file's own datasourceId split |
| evidence_uniprot_variants | 34,765 | 39,844 | **superset** | distinct identifiers |
| evidence_genomics_england | 43,053 | 31,665 | **subset** | phenotype-split grain; release drops 8,807 red rows (`9e02ad61`) |
| evidence_crispr | 517 | 713 | **superset** | pre-mapped ProjectScore |
| evidence_cancer_biomarkers | 1,302 | 1,441 | **superset** | 2018 associations vs 2026 sources stated |
| evidence_cancer_gene_census | 74,341 | 82,074 | **superset** | resourceScore provenance undocumented (`9e02ad61`) |
| evidence_impc | 893,414 | 5,219,733 | **superset** | model grain; release cutoff-41 + dedup + human mapping not re-run (`9e02ad61`) |
| evidence_gene_burden | 55,959 | 9,027,551 | **superset** | FinnGen raw burden-test grain; AZ/Genebass skipped (volume) |
| evidence_clingen | 4,106 | 3,733 | **subset** | snapshot drift + excluded/ unshipped; Refuted-on-same-footing stated (`4b3bc3e8`) |
| evidence_orphanet | 6,784 | 8,503 | **superset** | every association stated; release's 6 exclusions + 0.5 policy not restated (`4b3bc3e8`) |
| evidence_reactome | 10,749 | 11,492 | **superset** | order-dependent array excluded from the key (`db097d46`) |
| evidence_uniprot_literature | 6,396 | 7,697 | **superset** | label-load-bearing composition, 60 collision groups (`db097d46`) |
| evidence_expression_atlas | 238,857 | 242,545 | **superset** | unstated 0.05 ceiling + [62,100] floor declared (`db097d46`) |
| evidence_gwas_credible_sets | — | — | **blocked** | study index behind GCP auth; candidate universe declared as l2g_prediction |
| evidence_europepmc | — | — | **blocked** | literature corpus absent (`c3a5fa69`) |
| evidence_clinical_precedence | — | — | **blocked** | no pinned raw input — derived-only |
| evidence_crispr_screen | 21,631 | 479,513 | **superset** | all hit calls stated as-is; release's filter chain quantified in the binding (`f7cdde44`) |

### Associations and model views

| dataset | published | declared | verdict | reason |
|---|---|---|---|---|
| association_overall_direct | 4,367,603 | 6,472 edges | **subset** | 2 of ~20 datasources scored; upward propagation verified (`2254886d`) |
| association_overall_indirect | 11,684,065 | 60,732 edges | **subset** | is_a-only reflexive closure, coalesced-scoped |
| association_by_datasource_direct/indirect | ~20 datasources | 6,474 triples | **subset** | intogen + gene2phenotype only; published relation unbound (`2e3889c0`) |
| association_by_datatype_* | — | — | **declared absent** | neither source states datatypeId; the partition would add nothing (`2254886d`) |
| credible_set | 5,985,854 | 5,985,854 | **exact** | post-validation annotation not re-run (`68683046`) |
| credible_set_variant | 141,221,750 | 141,221,750 | **exact** | full-volume edges, 15 statistics as properties |
| l2g_prediction | 3,897,376 | 61,590,763 | **grain** | feature universe declared; model execution out of scope (`1e79c922`) |
| colocalisation | 312,369,386 | — | **blocked** | staging DAG; no raw assets (`1e79c922`) |

### Interaction, clinical, drug family

| dataset | published | declared | verdict | reason |
|---|---|---|---|---|
| interaction | 12,067,375 | 11,613,440 | **subset** | no reverse duplication; direction stated (`c11135a0`) |
| interaction_evidence | 22,620,749 | 21,770,215 | **subset** | release PK not restated (`c11135a0`) |
| clinical_report | 237,073 | 298,982 | **superset** | 3 of 6 providers; EMA/PMDA/AACT-registry unreadable; FDA filter unstated (`66a58da6`) |
| clinical_indication | 67,972 | 52,161 | **subset** | no max-stage/QC policy in the staged assets (`66a58da6`) |
| clinical_target | 17,280 | 10,759 | **subset** | derived from the graph's OWN MoA + study-mapping relations; 7,716 pairs lack mapping links (`f8287f3e`) |
| drug_mechanism_of_action | 8,526 | 10,890 | **superset** | ungated candidates; release gate visible only in the kept view (`3f481aef`) |
| pharmacogenomics | 33,485 | 41,684 | **superset** | declared grain difference — no variant explosion (`3f481aef`) |
| pharmacovigilance | — | — | **blocked** | input/openfda absent (`3f481aef`) |
| drug_warning | — | — | **blocked** | ChEMBL pg_dump only (`7b106f49`) |
| chemical_probe | 1,265 rows / 1,248 probes | 1,244 pairs | **subset** | symbol→ENSG path stated; UniProt fan-out (17 probes) not re-derivable (`f8287f3e`) |
| literature_entity_lut | — | — | **blocked** | corpus absent + private export (`c3a5fa69`) |
| literature_vector | — | — | **blocked** | corpus absent — model shipped, corpus not |

## 4. What exactness proves

Eleven datasets are re-derived EXACT — identical counts, id sets verified or count-equal:

| dataset | rows | what the exactness pins down |
|---|---|---|
| target | 78,733 | the canonical-chromosome Ensembl universe (`f72ebfec`) |
| transcript | 644,292 | the ENST index over that universe |
| so | 2,620 | the pinned OLS export's labelled classes; dialect declared, not rewritten |
| biosample | 35,594 | the ranked uberon→efo→CL merge with cell-root scoping, declared |
| disease_hpo | 32,180 | the multi-ontology export as written; name-vs-content divergence stated (`6e51b113`) |
| homology | 3,817,240 | source-accession identity; the release's symbol invention not reproduced |
| reactome | 2,889 | human pathways + the 2,905 stated parent→child edges |
| go | 48,340 | OBO stanzas as written; 10,248 obsolete kept as the release keeps them |
| target_tractability | 528,332 | the 11 off-canon genes ARE the release's drops — set equality verified (`741c85ce`) |
| credible_set | 5,985,854 | id sets identical, 0 orphans both ways (`68683046`) |
| credible_set_variant | 141,221,750 | full-volume memberships, pair keys unique, 15 statistics as edge properties |

**152,397,824 rows.** What this establishes: for these datasets the pinned assets fully determine
the release — the release adds nothing semantically load-bearing beyond them. The credible-set
pair is the strongest case: referentially exact against the published datasets, so the entire
published-vs-intermediate divergence is post-validation annotation (confidence buckets,
replication flags, rescalings, EAF fills — `68683046`), not data. Two caveats keep the claim
honest: exactness is about row sets, not meanings — disease_hpo is count-exact while its name lies
about scope, and homology is count-exact while the release invents symbols — and where the release
is exact, the declaration still states what the exact rows mean. The same row set can be asserted
with the distortions stated or hidden; the discipline is what differs, not the data.

## 5. The blocked remainder

The ledger's final tally (B-28, `f6091556`): **46 of 64 datasets declared; the remaining 18
blocked**, each with a stated reason — never a silent skip.

| blocker | datasets | one line |
|---|---|---|
| credentials (GCP auth: open-targets-eu-dev, private buckets) | `study` | every raw asset is a staging-DAG output fetch_input.sh never fetched; the QC policy chain is unreachable from the mirror regardless (`c6055baa`, `c3a5fa69`) |
| | `evidence_gwas_credible_sets` | the study index (studyId→diseaseIds/pubmedId) is behind auth; the candidate universe is declared instead as l2g_prediction |
| postgres (pg_restore required; no postgres tools — user decision) | `chembl_bioactivity` | the ChEMBL 37 dump is PGDMP custom-format binary nested in a tar; magic verified, no decoder available (`7b106f49`) |
| | `drug_warning` | built solely from the same undecodable dump (`3f481aef`) |
| | `gene_sets` ChEMBL third | 2 of 3 thirds declared (GO + Reactome = 20,074); the ChEMBL target-class third is blocked (`f8287f3e`) |
| corpus + disk (161 GB > disk) | `evidence_europepmc` | the literature corpus is absent (Europe PMC OA XML 161 GB); match/cooccurrence intermediates absent too (`c3a5fa69`) |
| | `literature_entity_lut` | corpus absent + private export |
| | `literature_vector` | the model ships, the corpus does not — vectors neither reproducible nor inspectable |
| staging computation (re-deriving would be reconstruction, not declaration) | `colocalisation` | a staging DAG: 312M-row pairwise overlap over 141M memberships, CLPP/h3/h4 posteriors, 1e-4/1e-5 priors; no raw assets in the mirror (`1e79c922`) |
| | `evidence_clinical_precedence` | no pinned raw input — a derived relation over derived relations |
| absent input | `pharmacovigilance` | input/openfda absent (FAERS archives + blacklisted events; 100 GB+ size-skip) (`3f481aef`, `c3a5fa69`) |
| declared absent with reason | `association_by_datatype_direct` / `_indirect` | neither pinned evidence source states a datatypeId — the release stamps per-source constants, so a per-datatype view would add nothing beyond the per-datasource partition (`2254886d`) |

Note: the two `association_by_datasource` views are declared as a published relation (6,474
triples) but left unbound — the edge's single score slot cannot carry them (`2e3889c0`).

## 6. Conclusion

The release leaves a large fraction of its semantics implicit, and the measurements say where. The
strongest exposures:

1. **The disease namespace is policy.** 57,990 source terms become 46,288 published terms through a
   priority table that appears in no release document, with tie-breaks left to sort stability
   (`c012e9be`, `c0b95193`).
2. **The core claim is scored by undeclared constants.** Association scores come from ~15 config
   values — weights 0.2/0.5/1.0, the top-50 cap, rank-squared weighting, and a normaliser
   (Σ_{1..1000} 1/i²) mismatched with the cap so the documented [0,1] range is unreachable
   (`e2061830`, `ebda57b5`).
3. **Identity is fabricated from names and hashes.** Evidence ids are sha1 over label lists —
   measurably colliding (cosmic 6,665) — while the release's own MD5 interval key repeats 2,246×
   and the xxhash64 interaction id hashes display-ish columns (`9e02ad61`, `56dc0c19`, `c11135a0`).
4. **Absence leaves no trace.** The crispr_screen funnel 479,513→21,631, the unshipped `excluded/`
   directories, and a null p-value promoted to score 1.0 are invisible to any consumer of the
   release alone (`f7cdde44`, `4b3bc3e8`, `db097d46`).
5. **Declared meaning contradicts data.** A dead `leaf` field (46,288/46,288 False), a stale
   "potential drug target" description no filter implements, WITHDRAWAL reading as APPROVAL, and
   `numberMutatedSamples` meaning cohort size (`c0b95193`, `f72ebfec`, `c9698e77`, `d00d8086`).

What a meaning-first declaration discipline would have forced: every identity decision declared with
its measured collisions; every threshold declared at the point of comparison with its direction
stated; every shortfall stated in the binding that carries it; adapters that decode only, so each
transformation is visible in the plan; and exclusion ledgers instead of silent survivors. The
re-derivation does not improve the release's data — where the pinned assets determine a dataset, the
release is exact to the row (152,397,824 rows across eleven) — it improves the release's account of
itself: the graph asserts what its assets support, and never what they do not.
