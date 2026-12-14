# Open Targets 26.12 — core entity contracts (read-only research)

Scope: `target`, `disease`, `variant`, `transcript`, `study`, `biosample`, `drug_molecule`.
Sources: `source/input/` + `source/intermediate/` (mirror of otp-26.12), `pipeline/` (pts transformers,
datamodels, orchestration configs). Output row counts from `datamodels/outputs/*.py` docstrings
(generated from the 26.12 release). `source/output/` inspected only for schema/verification.
Asset status verified against `input/` on disk; **gaps** are paths the pipeline config names that
`fetch_input.sh` never fetched (staging DAG outputs live elsewhere).

---

## 1. target — 78,733 rows

**Dataset.** Core annotation for drug targets (genes/proteins), keyed on Ensembl gene ID. The
croissant description claims a "potential drug target" filter (canonical assembly or reviewed
UniProt product) — the data does not apply it (see issues).

**Assets** (all present, under `source/input/`):
| File | Format | Feeds |
|---|---|---|
| `ensembl/homo_sapiens/` (gene, transcript, transcript_attrib, translation, xref, object_xref, external_db, seq_region, coord_system, analysis, attrib_type, exon, exon_transcript `.txt.gz` + `.sql.gz`) | MySQL core dump 116 | gene universe, coords, protein IDs, canonical transcript, signalP, AlphaFold, RNAcentral xrefs |
| `target/genenames/hgnc_complete_set.json` | JSON | symbol/name precedence, HGNC IDs, UniProt mapping, obsolete symbols/names |
| `target/uniprot/uniprot.txt.gz` (+ `uniprot-ssl.tsv.gz`) | flat file | synonyms, function descriptions, subcellular locations, dbXrefs, isoform accessions |
| `chembl/chembl.tar.gz` | Postgres dump | targetClass via `component_sequences`→`protein_classification` |
| `target/go/goa_human.gaf.gz`, `goa_human_rna.gaf.gz`, `goa_human_eco.gpa.gz`, `ensembl.tsv` | GAF/GPA/TSV | GO annotations (protein + RNA), ECO evidence |
| `target/gnomad/gnomad_constraint_metrics.tsv.bgz` | TSV | constraint (syn/mis/lof) |
| `target/hallmarks/cosmic-hallmarks.tsv.gz` | TSV | COSMIC cancer hallmarks + attributes |
| `target/hpa/subcellular_location.tsv.zip`, `subcellular_locations_ssl.tsv` | zip/TSV | HPA subcellular locations |
| `target/ncbi/Homo_sapiens.gene_info.gz` | TSV | NCBI synonyms |
| `target/reactome/Ensembl2Reactome.txt` + `output/reactome` (from `input/reactome/ReactomePathways.txt`) | TSV | pathway annotations |

**OT reference.** `pts/src/pts/transformers/target/{__init__,assemble,ensembl,hgnc,uniprot,go,hallmarks,constraint,hpa,ncbi,reactome,chembl_class,lists}.py`, `utils/ensembl/{core,queries}.py`; schema `datamodels/.../outputs/target.py`; step config `pts/config.yaml` (`target:`).

**Grain & identity.** One row per Ensembl gene on a canonical chromosome (1–22, X, Y, MT); `id` = ENSG CURIE (PrimaryKey). All biotypes included (34,866 lncRNA, 20,107 protein_coding, …). `approvedSymbol` fallback chain: HGNC → Ensembl → **the gene id itself**.

**Semantics.** Ensembl core → genes filtered to `ENSG*` + canonical chromosomes; biotype/approvedName have the regex `[Tt][Ee][Cc]` stripped and name truncated at `[`. HGNC left-join wins symbol/name; UniProt entries gathered per gene **through HGNC's uniprotIds** (inner join — genes without HGNC lose UniProt data); proteinIds deduped per accession by source priority swissprot > trembl > uniprot > ensembl > other; obsolete UniProt entries get invented source `uniprot_obsolete`. GO: GOA human joined by UniProt accession **or approvedSymbol**; RNA GAF mapped via RNAcentral→Ensembl lookup; `NOT|...` qualifier rows dropped. Hallmarks joined **by approvedSymbol**. gnomAD constraint kept where `canonical=='true' & transcript_type!='NA'`; `upperRank/upperBin/upperBin6` = ntile bins of `lof.oe_ci.upper_rank`. NCBI synonyms joined by parsing `Ensembl:ENSG…` out of gene_info's `dbXrefs` string. dbXrefs union minus GO/Ensembl entries; synonyms deduped keep-first; `tss` from canonical transcript (strand-dependent), null when the canonical transcript sits on another chromosome.

**Absence & coverage.** All annotations are left joins → null/empty lists; a gene with no HGNC record still ships (symbol = its ENSG id). Obsolete HGNC symbols/names are data, not absence.

**Semantic issues.**
1. **Stale dataset description**: "potential drug target … reviewed protein product" — no such filter exists; the dataset is every Ensembl gene on canonical chromosomes.
2. **Identity by symbol**: hallmarks and (partly) GO attach via `approvedSymbol` join — a symbol collision or HGNC rename silently misattributes evidence.
3. `approvedSymbol` can literally be an Ensembl gene id (coalesce fallback) — downstream "symbol" consumers get a non-symbol.
4. The `tec` substring strip on names/biotype is an undocumented text hack (any gene name containing "tec" is altered).
5. `uniprot_obsolete` and `ensembl_PRO` are source labels invented/mixed-case in code; proteinIds source priority is hidden policy.
6. Constraint bin thresholds are data-derived (ntile over the release's own ranks) — not reproducible across releases without the file.
7. Canonical-transcript chromosome-mismatch rule silently nulls `tss` and RNAcentral xrefs.

---

## 2. disease — 46,288 rows

**Dataset.** Core annotation for diseases/phenotypes; EFO-OTAR-slim is the scaffold, but merged MONDO/HP/Orphanet/GO/OTAR terms share the id space.

**Assets** (present): `input/disease/efo_otar_slim.json` (OBO Graph JSON, 103 MB) is the **only** input to this dataset. (`mondo.json`, `hp-full.json`, `phenotype.hpoa` feed `disease_phenotype`/`disease_hpo`, not `disease`.)

**OT reference.** `pts/.../transformers/disease/{disease,coalescing,ontology_ids}.py`; `schemas/ontology.py`; `datamodels/.../outputs/disease.py`; config `disease:` → `transform disease_efo`.

**Grain & identity.** One row per surviving ontology term. `id` = CURIE (last URI segment, e.g. `EFO_0001376`, `GO_0000050`, `OTAR_0000020`); `code` = full URL. PrimaryKey = `id`.

**Semantics.** Before filtering, two coalescing passes resolve identity: (1) case-insensitive **label collisions** across ontologies — lower-priority ontology's term is superseded by priority table mondo(1) < efo(2) < oba(3) < orphanet(4) < hp(100) < other(99); (2) **cross-ontology xref equivalence** (labels may differ) with a fan-out cap of 40 (a shared xref held by >40 terms is a hub, not an identity); merge prefixes efo/mondo/hp/orphanet/oba only (GO, MP deliberately excluded); the measurement branch `EFO_0001444` never merges with terms outside it. Losers get `meta.deprecated` + an `IAO_0100001` pointer; replacement chains are followed to the first live term when unambiguous (cycles/dangling left, logged). Merged-away terms' synonyms and labels are **donated** to the survivor. Then: keep CLASS & non-deprecated; parents from `is_a`; children inverted; ancestors/descendants by iterative closure; `therapeuticAreas` = therapeutic-area ancestors + self-reference for therapeutic areas themselves (`isTherapeuticArea` from EFO subset tag `therapeutic_area`); synonyms pivoted by predicate, newlines stripped; `obsoleteTerms`/`obsoleteXRefs` roll up deprecated terms via IAO pointers.

**Absence & coverage.** Deprecated/merged terms leave the row set but survive as `obsoleteTerms` entries of the survivor; a term's former names survive as its synonyms. `children/ancestors/…` are `[]` not null.

**Semantic issues.**
1. **`ontology.leaf` is always False** — computed as `descendants.is_null()` *after* `fill_null([])`. Verified on 26.12 output: 46,288/46,288 False. The field is dead.
2. Identity resolution by **label equality + a hardcoded ontology priority table** is a curation policy living in code; HP terms lose every collision (rank 100). Not stated in any release doc.
3. Xref fan-out cap **40** is an undocumented threshold deciding when a shared xref stops being identity.
4. `id`/`code` duality: `ontology.sources.url` == `code`, `sources.name` == `id` — the struct restates the columns.
5. "Disease" includes 470 GO terms and OTAR-local ids; the scope sentence ("any disease, phenotype, biological process or measurement with any causality relationship to a human target") is doing all the work.
6. Ambiguous replacement pointers (a term naming two different successors) are left unresolved and only logged — silent divergence risk.

---

## 3. variant — 8,518,109 rows

**Dataset.** Core variant index: variants included when any phenotypic information exists (GWAS/molQTL credible sets, ClinVar/EVA, UniProt variants, ClinPGx), annotated by fastVEP + joined predictors.

**Assets.**
| Path | Status |
|---|---|
| `input/evidence/uniprot_variants.json.gz`, `input/evidence/eva.json.gz` (ndjson) | present |
| `intermediate/validated/credible_set_variant/` (parquet) | present |
| `intermediate/variant/foldx/` (parquet; FoldX output of missing `input/variant/foldx`) | present |
| `input/ensembl/homo_sapiens/`, `input/pharmacogenetics/` (→ `output/pharmacogenomics`) | present |
| **GAP**: `input/variant/{reference/*.fa.gz,*.gff3,*.pep.all.fa.gz, gerp/*.bw, vep_cache/*, variation/{protein_function_predictions,translation_md5,attrib}.txt.gz, alphamissense/*, loftee/human_ancestor.fa.gz, gnomad/, gpn_star/, foldx/, lof_curation/curation.csv}` | missing — not fetched by `fetch_input.sh` |

**OT reference.** `pts/.../transformers/variant/{variant,inputs,rows,chromosome,prepared,settings,foldx}.py`, `variant/index/{rows,annotations}.py`, `variant/annotators/*` (alphamissense, gerp, gpn_star, loftee, sift, bigwig), `variant/vep/*`; `datamodels/.../outputs/variant.py` + `vocabularies.py`; config `variant:` (+ PPP override adds `intermediate/variant/lof_curation`).

**Grain & identity.** One row per (chromosome, position, ref, alt). `variantId` = `{chrom}_{pos}_{ref}_{alt}` **invented from coordinates**, or `OTVAR_{chrom}_{pos}_{md5}` when >300 chars (`hash_threshold: 300`). Alleles constrained to `[ACGTN]+` by the model; chromosomes 1–22/X/Y/MT.

**Semantics.** Union of variant rows from 4 sources (UniProt variants, EVA, pharmacogenomics output, validated credible-set variants incl. locus variants); rows without a lead variant dropped even if a locus exists; invalid positions/alleles discarded at collection (allele charset `[GCTA.]`). fastVEP annotates consequences per chromosome; `mostSevereConsequenceId` via a corrected SO mapping (unknown term → null). `rsIds` + dbXrefs (`ensembl_variation`, `clinvar` VCV-ids, `omim` `<entry>#<variant>`) come from the **VEP 116 cache's colocated variants**. `variantEffect`: SIFT from the canonical transcript with the **lowest** score (deliberate reversal of gentropy's highest), LOFTEE/GERP/AlphaMissense from the first transcript with the row's highest score; `normalisedScore` = per-method min-max into [-1,1]. gnomAD `alleleFrequencies` merged by variantId from the gnomAD annotation dataset (populations are gnomAD `_adj` groups). FoldX amino-acid effects via the first transcript with an amino-acid change (`plddt_threshold: 0.7`). GPN-Star scores binned by **hardcoded** quantile cut-offs pinned to a commit. `hgvsId` published only when the variant has a canonical-transcript consequence or no reported transcripts. `variantDescription` is generated English prose.

**Absence & coverage.** Arrays `[]` where nothing annotates; variants with no VEP consequence still ship (position not null) with boilerplate descriptions; chromosomes without cache `all_vars` lose colocated ids (warning only).

**Semantic issues.**
1. **Identity invented from coordinates** — not an rsID, not HGVS; long variants collapse to an md5 content hash (collision assumption, and the `protvar` dbXref uses the *pre-hash* id — identity leaks across the hash boundary).
2. Inclusion policy ("any phenotypic information") is operationalised as exactly these four sources; the choice and its asymmetries are nowhere stated.
3. Allele charset mismatch: collection accepts `[GCTA.]` (dots = missing), model demands `[ACGTN]+` — how `.` rows survive is implicit.
4. `normalisedScore` min-maxes incomparable methods (SIFT p-value vs GERP rs vs AlphaMissense) into one [-1,1] scale — comparability is fiction.
5. `variantDescription` is machine prose with broken grammar ("Intergenic variant no gene in window") — meaning exists only in prose.
6. Undocumented thresholds: `hash_threshold=300`, `plddt_threshold=0.7`, GPN-Star cut-offs (-2.392/-5.448/-9.851/-13.698) measured from one commit's histogram.
7. `alleleFrequencies[].populationName` is a **closed** enum (`GnomadPopulation`) — a new gnomAD release's ancestry groups fail validation by design.
8. `mostSevereConsequenceId` is declared non-null but built with `default=None` — the invariant "every VEP consequence term is in the SO map" is untested prose.

---

## 4. transcript — 644,292 rows

**Dataset.** Per-transcript index from the Ensembl core database: coordinates, biotype, protein/UniProt/AlphaFold ids, curation flags, exons.

**Assets.** `input/ensembl/homo_sapiens/` (same Ensembl 116 core dump as target) — present.

**OT reference.** `pts/.../transformers/transcript.py`; `utils/ensembl/queries.py` (`transcripts`, `translation_xrefs`, `transcript_rnacentral`, `TRANSCRIPT_ATTRIBUTES`); `datamodels/.../outputs/transcript.py` + `vocabularies.py` (`TranscriptBiotype`, `TranscriptFlagLabel/Value`); config `transcript:`.

**Grain & identity.** One row per Ensembl transcript of a gene on a canonical chromosome; `transcriptId` = ENST CURIE (PrimaryKey); `targetId` = ENSG gene id. Patch/scaffold transcripts silently excluded.

**Semantics.** Transcripts of canonical-chromosome genes; coordinates + strand; `transcriptionStartSite` strand-derived. `flags` from `transcript_attrib` codes: static presence-flags (mane/select, mane/plus_clinical, gencode_primary/true, ensembl_canonical/true) then appris with value renamed `principal1`→`principal_1` (GENCODE spelling policy in code); the attribute *value* (e.g. the MANE RefSeq accession) is **not** published. `proteinId` from translation (null for non-coding); UniProt swissprot/trembl/isoform + AlphaFold ids from translation xrefs and protein features; `dbXrefs` = RNAcentral accessions only; exons with coordinates in rank order.

**Absence & coverage.** Empty xref lists → null (`_non_empty`); non-coding → null proteinId; no flags → `[]`.

**Semantic issues.**
1. `TranscriptBiotype` is a **closed** enum — any new Ensembl biotype fails validation; the model, not the data, decides what exists (stated policy in datamodels AGENTS, invisible to consumers).
2. APPRIS value rewriting is a cosmetic spelling fix hidden in a regex; output spelling matches neither GENCODE tags nor UniProt.
3. The same MANE fact is published differently across datasets: transcript flags drop the RefSeq accession, while `variant.transcriptConsequences.maneSelect` carries it — inconsistent treatment, no stated reason.
4. RNAcentral accessions carry an invented `_9606` human suffix in some contexts ("as a human sequence is identified in interaction data") — identity composed from a species tag.
5. Canonical-chromosome filter drops patch/scaffold transcripts with no coverage note.
6. `target.tss` and `transcript.isEnsemblCanonical` must agree (both derive from the same canonical-transcript attribute) but the consistency is implicit, declared nowhere.

---

## 5. study — 3,969,781 rows

**Dataset.** Metadata for GWAS and molecular-QTL studies; molQTL studies are split per trait/biosample/condition, so one publication yields tens of thousands of rows.

**Assets — ALL MISSING from the mirror** (staging-DAG outputs; `fetch_input.sh` fetched none of these):
| Path (config-named) | Producer |
|---|---|
| `input/gwas/gcca/study`, `input/gwas/gcss_pics/study`, `input/gwas/gcss_susie/study` | gwas_catalog_harmonisation / sumstats DAGs |
| `input/gwas/finngen_gwas/study` | finngen_gwas_ingestion |
| `input/molqtl/eqtl_catalogue/study`, `ukb_ppp_eur/study`, `finngen_multiome/study` (+PPP: `finngen_meta`, `pgc`, `otar2077/microglia`, `eQTLGen/single_cell_eqtl`, `eQTLGen/coeqtl`, `deCODE_proteomics`, `sle_map`, `bigbrain/{eqtl,sqtl}`) | respective ingestion DAGs |
| `input/heritability_estimate` | gwas_catalog_heritability_estimate (LDSC) |
| `input/ot_curation/genetics/superseded_studies.tsv` | opentargets/curation (PPP only) |

Graph-internal lookups present: `output/target`, `output/disease`, `output/biosample`.

**OT reference.** `pts/.../transformers/{study,study_deconvolution}.py`, `utils/quality_flags.py`, `evidence/utils/luts.py::build_disease_lut`; `schemas/study.py`; `datamodels/.../outputs/study.py` + `vocabularies.py` (`StudyType`, `LdPopulation`); config `study:` + `ppp/pts.override.yaml`.

**Grain & identity.** One row per accepted `studyId` (source-assigned: GCST…, project-internal molQTL ids). PrimaryKey = studyId.

**Semantics.** GWAS Catalog records from three projects are **deconvoluted** first: per studyId, records merged — conflicting scalar fields prefer the first configured source, most granular (fewest) mapped traits win, QC flags reconciled (NO_OT_CURATION dropped when any record has sumstats; SUMSTATS_NOT_AVAILABLE dropped when any has sumstats). Then the validation pass flags: unsupported study types; deprecated project ids; unresolvable gene (non-GWAS, must hit target index); disease resolution by joining `traitFromSourceMappedIds` through a disease LUT that maps **every id incl. obsolete terms** onto the current id (GWAS with zero resolved diseases flagged); unresolvable biosample (non-GWAS); case-case design; sample-size arithmetic (cases+controls vs samples, null/0 distinctions); LDSC heritability appended into `sumstatQCValues` (one deterministic estimate per study); duplicate studyIds resolved keeping the first *valid* record ranked by canonical JSON content (qualityControls excluded from the key); superseded studies flagged only when the replacement is present and itself valid. Rows with any flag in `invalid_qc_reasons` (12 platform / 13 PPP) go to `excluded/study` — **never published**.

**Absence & coverage.** Excluded studies vanish from the release (no tombstone); `pubmedId` empty→null; `nCases/nControls` 0 vs null distinction drives flags; sumstats absence is a flag + `hasSumstats`, not exclusion.

**Semantic issues.**
1. **QC policy is a config list of enum names**; the actual thresholds (SMALL_NUMBER_OF_SNPS, FAILED_PZ_CHECK, mean-beta, GC-lambda, NO_OT_CURATION) are set upstream in gentropy staging — invisible in pts, and the staging assets are absent from the mirror, so the provenance chain is broken here.
2. `qualityControls` are **prose strings** ("Study has non empty or zero nCases…"); meaning exists only in the sentence + a duplicated Literal enum.
3. Duplicate-study winner chosen by JSON-content ranking — deterministic but arbitrary; a study's published metadata depends on file order within a source.
4. One publication → many studies is a splitting policy (trait × biosample × condition) with no stated grain rationale; `studyId` is source-internal, not a stable cross-source key.
5. Disease/background-trait mapping uses obsolete-term LUT — a study's `diseaseIds` can silently move when the disease graph changes.
6. `summarystatsLocation` is a `gs://` vault path — a pointer to data outside the release with no availability guarantee.

---

## 6. biosample — 35,594 rows

**Dataset.** Integration of tissue/cell-type/cell-line metadata from UBERON, CL and EFO ontologies.

**Assets** (present): `input/biosample/cl.json` (40 MB), `uberon.json` (55 MB), `efo.json` (177 MB) — OBO Graph JSON exports.

**OT reference.** `pts/.../transformers/biosample.py` (documented port of gentropy's `BiosampleIndexStep`); `schemas/ontology.py`; `datamodels/.../outputs/biosample.py`; config `biosample:`.

**Grain & identity.** One row per distinct `biosampleId` (PrimaryKey) across the three graphs; ids are CURIEs **only after stripping exactly two URL prefixes** (`http://purl.obolibrary.org/obo/`, `http://www.ebi.ac.uk/efo/`).

**Semantics.** Each graph parsed node-by-node: `biosampleName` = coalesce(label, id); description/xrefs/synonyms taken as-is. Parents = `is_a` **and** `BFO_0000050` (part_of) merged into one hierarchy (disease keeps them separate); children inverted; ancestors/descendants by iterative join closure. EFO terms kept only if `CL_0000000` (cell root) is an ancestor. Merge order **[uberon, efo, cell_ontology]** — scalars take first non-null (so Uberon wins name/description over CL for shared ids), lists unioned.

**Absence & coverage.** Nodes with no parents are absent from the closure (row still present); list columns normalised to `[]`, never null.

**Semantic issues.** (Most are *acknowledged in the module docstring* — OT knows.)
1. **No `type=='CLASS'` and no deprecated filtering**: every graph node becomes a row. Verified on 26.12 output: 8,302 **GO** terms, 525 NCBITaxon, 241 RO relation terms, 1,006 PR, 813 CHEBI, 428 CLO, 377 CLM — and **1,338 rows whose `biosampleId` is still a full URL** (734 `https://…`, 604 `http://…`) because only two prefixes are stripped. "Biosample" is not scoped to biosamples.
2. Obsoleted CL/UBERON terms remain as live rows (no deprecated handling at all, unlike disease).
3. `biosampleName` can be the id (coalesce fallback) — a "name" field that is sometimes an identifier.
4. Merge precedence uberon→efo→CL is surprising and only justified by faithfulness to gentropy's merge order.
5. `is_a` and `part_of` conflate into one `parents` list — "parent" means two different relations with no discriminator.
6. The EFO ancestry filter (`CL_0000000`) is the *only* scoping decision, and it is expressed as a hardcoded CURIE.

---

## 7. drug_molecule — 19,402 rows

**Dataset.** Core annotation for drug/clinical-candidate molecules: ChEMBL molecules meeting any of four "is a drug" criteria.

**Assets.**
| Path | Status |
|---|---|
| `input/chembl/chembl.tar.gz` (2 GB Postgres dump: molecule_dictionary, compound_structures, molecule_hierarchy, molecule_synonyms, compound_structural_alerts, structural_alerts, structural_alert_sets) | present |
| `input/drug/drugbank.csv.gz` (DrugBank→ChEMBL mapping) | present |
| `input/clinical_report/aact_trial_extraction_v2/data.parquet` | present |
| **GAP**: `input/drug/unii/UNII_Data.zip`, `input/drug/unii/UNIIs.zip` (FDA UNII lists) | missing |
| Graph intermediates: `intermediate/chembl_molecule/` (present); `output/chemical_probe` (← `input/target/chemicalprobes/{probes.xlsx,probes_links.csv}`, present), `output/drug_mechanism_of_action` (← `input/drug_mechanism_of_action/*`, present), `output/clinical_report` (← `input/clinical_report/*`: aact.zip, ema_medicines.xlsx, ttd.txt, drugs_at_fda.json.zip, mining_*, chembl_mapping.parquet — present), `output/disease` | present/derivable |

**OT reference.** `pts/.../transformers/{chembl_molecule,drug_molecule}.py`, `utils/{unii,aact_synonyms}.py`, `clinical_mira/*`; `schemas/drug_molecule.py`; `datamodels/.../outputs/drug_molecule.py`; config `chembl_molecule:` + `drug_molecule:`.

**Grain & identity.** One row per qualifying ChEMBL molecule; `id` = CHEMBL accession (PrimaryKey, pattern-checked).

**Semantics.** *Intermediate (`chembl_molecule`)*: raw tables joined — synonyms/trade names from `molecule_synonyms` (TRADE_NAME split out), DrugBank xref, parent/child hierarchy (self-parent removed), molblock truncated at `M  END` (ChEMBL ships full SDF records; regex hack documented), `drugType` = molecule_type with `'Unknown'` fallback, `name` = pref_name; PAINS alerts collected (per alert *set name* — a renamed set must fail the build). Optional: UNII annotation by InChIKey match, then AACT trial synonyms **mined by name** against molecule labels/parent/children, deduped case-insensitively; AACT synonyms that are another molecule's INN dropped. *Output (`drug_molecule`)*: max clinical stage per drug from clinical reports with **WITHDRAWAL and PHASE_4 folded into APPROVAL**, then **rolled up to parent molecules** (parent gets best stage of itself + children; children keep their own); per-(drug, disease) max-stage indications computed; `is_drug` filter = drugbank xref OR clinical report OR mechanism of action OR chemical probe; `description` is generated English prose; stage defaulted to UNKNOWN.

**Absence & coverage.** Molecules failing all four criteria are excluded (not tombstoned); `name` falls back to first ChEMBL synonym then to the CHEMBL id; no clinical report → description carries no stage clause; `structuralAlerts` computed in the intermediate but **never published** ("drug_molecule does not read them").

**Semantic issues.**
1. **The definition of "drug" is a 4-way OR in code** (`_is_drug`), and the published description lists a *different* four criteria (known indication / known MoA / DrugBank / chemical probe) — prose policy vs code policy diverge; neither is machine-checkable.
2. **A withdrawn drug reads as approved**: WITHDRAWAL→APPROVAL folding erases the most decision-relevant distinction in the stage field.
3. Parent/child stage roll-up is asymmetric (parents inherit children's best stage, children keep own) — "maximum clinical stage" means different things on different rows.
4. **Name-based identity**: AACT synonyms attach molecules to trial drug names by string matching (then INN-based repair); identity resolution by prose, not accession.
5. `indications` are computed but **not published** — per-indication truth exists only inside the `description` sentence (with grammar rules: ≤2 indications named, sorted labels).
6. PAINS structural alerts are built and then discarded — a QC signal computed, published nowhere, referenced nowhere.
7. `chembl.tar.gz` is a Postgres dump requiring gigabytes of restore — the "asset" is not relational; schema knowledge lives in `pts/postgres` table lists, not in the asset.

---

## Cross-cutting findings (for the ekatlas re-imagining)

1. **Identity is repeatedly invented from names, symbols or coordinates**: hallmarks & GO by gene symbol; NCBI via string-parsed `dbXrefs`; variantId from coordinates + md5; disease merges by label collision + priority table; biosample `name`=id; AACT synonyms by string mining. A meaning-first graph should state each identity decision as a declaration, not inherit it from join keys.
2. **Policy lives in code/config, never in the release**: gnomAD ntile bins, GPN-Star cut-offs, `hash_threshold=300`, `plddt_threshold=0.7`, `invalid_qc_reasons` lists, ontology priority weights, xref fan-out cap 40, the `is_drug` OR, WITHDRAWAL→APPROVAL. Each is a candidate rule module with a stated limitation.
3. **Meaning exists only in prose**: `variantDescription`, drug `description`, `qualityControls` strings, the disease scope sentence, and the stale target description ("potential drug target" that no filter implements). `disease.ontology.leaf` is provably dead (always False).
4. **Absence is handled inconsistently**: `[]` vs null vs row-exclusion vs dead field (`leaf`) vs donated synonyms — no single convention; exclusion lists (`excluded/study`, `excluded/drug_molecule_failed_report`) are unpublished byproducts.
5. **Asset gaps block full re-derivation**: study (all raw staging inputs), variant (all `input/variant/*` reference/annotation assets), drug_molecule (UNII lists). target/disease/transcript/biosample are fully covered by the mirror.
