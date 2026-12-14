# OT 26.12 dataset contracts — ontology/target/drug datasets

Read-only research for re-imagining OTP 26.12 as an ekatlas graph. Paths are relative to `source/` (= /home/paul/data/otp-26.12); `pipeline/` is the OT pipeline repo (reference only). Transformers: `pipeline/pts/src/pts/transformers/`; models: `pipeline/datamodels/src/ot_datamodels/outputs/`; step wiring: `pipeline/pts/config.yaml`.

**Asset gaps found (release does not ship them):**
- `input/baseline_expression/**` — absent entirely: no GTEx `gene_tpm.gct.gz`, no PRIDE MSproteomics dir, no DICE dir, no `CxG-tabula_sapiens.h5ad`, and the curated `tissue-parent_mapping.tsv` / `celltype-parent_mapping.tsv` the published step requires. Only `intermediate/baseline_expression/aggregated/**` ships.
- Several datasets depend on *derived* OT datasets (`output/target`, `output/disease`, `output/drug_molecule`, `output/drug_mechanism_of_action`, `output/biosample`) — in ekatlas these are dependencies on other declarations, not assets.

---

## so — Sequence Ontology lookup

1. **Dataset**: Sequence ontology lookup table [Ontology] (croissant). 2,620 rows.
2. **Assets**: `input/so/so.json` — a single OLS JSON-LD export (`graphs[0][0].nodes/edges`).
3. **OT reference**: `so.py`; `outputs/so.py` (model: `id`, `label`).
4. **Grain & identity**: one row = one SO term; PK `id` rewritten from IRI (`http://purl.obolibrary.org/obo/SO_0005854` → `SO:0005854`).
5. **Semantics**: parse OLS nodes; keep `type == 'CLASS'`; keep ids containing `SO_`; drop null labels; rewrite IRI to CURIE; keep `lbl` as label. No hierarchy, definitions or relations carried over.
6. **Absence & coverage**: terms without a label dropped; non-CLASS nodes dropped; no obsolete/alt-id information published.
7. **Semantic issues**:
   - "Sequence Ontology" is whatever the OLS snapshot exported (2,620 terms vs the full SO); completeness is an unstated assumption about a third-party export, not a claim about SO.
   - Namespace filter is `id.str.contains('SO_')` — a substring test on the whole IRI, not a namespace check; any IRI containing `SO_` would pass.
   - The CURIE rewrite assumes exactly the `.../SO_xxxxx` IRI shape; other forms leak through.
   - It is a *lookup table* only: the model description says so, but nothing in the data marks that it cannot answer hierarchy or definition questions.

## go — Gene Ontology terms + hierarchy

1. **Dataset**: mapping between GO identifiers and their terms, incl. hierarchy, relationships, metadata [Ontology]. 48,340 rows (10,248 obsolete, kept).
2. **Assets**: `input/go/go.obo` (single OBO file).
3. **OT reference**: `go.py`; `outputs/go.py`; `schemas/go.py` (`go_schema`).
4. **Grain & identity**: one row = one GO term; PK `id` (`GO:xxxxxxx`); `altIds` published.
5. **Semantics**: parse with obonet keeping obsolete terms; per term keep label, namespace, altIds, `isA`, `partOf`, `regulates`/`negatively`/`positivelyRegulates`, `isObsolete`; compute `ancestors`/`descendants` over a hierarchy of `is_a`+`part_of` edges **restricted to same-namespace endpoint pairs**, intersected with non-obsolete term ids.
6. **Absence & coverage**: obsolete terms kept with flag; ancestors/descendants never include obsolete terms; `regulates` edges published but unused in any computed field.
7. **Semantic issues**:
   - The cross-namespace `part_of` exclusion (MF→BP edges would "propagate function annotations into process terms") is an ontological policy stated only in a code docstring.
   - Edge direction is inverted relative to intuition (obonet child→parent; `nx.descendants` yields ancestors) — a direction trap encoded as implementation detail.
   - Obsolete terms are kept but no `replaced_by`/primary-id mapping is published, so consumers cannot migrate identities without external data.
   - `regulates` relations are in the schema but play no role in ancestors — a consumer reading "hierarchy" fields would miss this.

## reactome — human pathway graph

1. **Dataset**: pathway metadata from Reactome [Ontology]. 2,889 rows.
2. **Assets**: `input/reactome/ReactomePathways.txt` (id, name, species — headerless TSV); `input/reactome/ReactomePathwaysRelation.txt` (src, dst relations; cross-species).
3. **OT reference**: `reactome.py`; `outputs/reactome.py`; `schemas/reactome.py`.
4. **Grain & identity**: one row = one human Reactome pathway (`R-HSA-*`); PK `id`.
5. **Semantics**: filter pathways where species column == literal `'Homo sapiens'`; build a DiGraph from all relation edges (non-human endpoints join as traversal-only nodes); remove cycles by deleting the last edge of each simple cycle; compute ancestors/descendants/children/parents; enumerate **all simple paths from every root** (in-degree 0), sorted by (length, root id).
6. **Absence & coverage**: non-human pathways never emitted; pathways with no relations still emitted (root paths empty); no version/date of the Reactome release in the dataset.
7. **Semantic issues**:
   - Species filter is a **string equality on a human-readable name** — identity-by-name.
   - Cycle-breaking policy (drop `cycle[-1] → cycle[0]`) is arbitrary and input-order dependent; the Scala predecessor enforced acyclicity structurally.
   - `path` = every root-to-node simple path: exponential, semantics ("hierarchical path") exist only in prose; downstream `topLevelTerm` silently takes `path[0]` (sort order is the de-facto policy).
   - Nothing enforces the docstring claim that cross-species edges "contribute nothing" — a human node adjacent to a non-human node would publish non-human ids in `children`/`ancestors`.

## homology — Compara homologue pairs

1. **Dataset**: Ensembl Compara homologue/ortholog pairs per target, resolved to Ensembl target identifiers [Target]. 3,817,240 rows; 25,537 targets; 13 species.
2. **Assets**: `input/target/homologue/species_EnsemblVertebrates.txt`; `input/target/homologue/homologies/{protein,ncrna}-<species>.tsv.gz` (13 species × 2); `input/ensembl/<species>/` core dumps (13 dirs present, **only 9 configured** via `ensembl_species`); derived `output/target` (`id`, `approvedSymbol`).
3. **OT reference**: `homology.py`; `outputs/homology.py`; `schemas/homology.py`.
4. **Grain & identity**: one row = (human `targetId`, homologue `targetGeneId`, species); `priority` = index of the homologue species in a hardcoded whitelist (0-based).
5. **Semantics**: keep Compara rows with human on either side; swap rows so the human gene is always the query (human–human paralogs appear twice, roles exchanged); restrict homologue species to the HGNC ortholog whitelist (13 species) via inner join on species *name*; resolve homologue symbols from Ensembl core dumps (empty name → gene id); restrict to targets present in `output/target` (inner join); parse `is_high_confidence` '1'/'0'/NULL.
6. **Absence & coverage**: homologue species outside the whitelist dropped; targets outside the OT target universe dropped; `isHighConfidence` nullable.
7. **Semantic issues**:
   - **Symbol invention**: final symbol is `coalesce(homologue-as-target approvedSymbol, Ensembl name, query human approvedSymbol)`. Rat/pig/frog/human paralogs have no core dump in the configured 9 species, so their symbol silently becomes the *human query gene's* symbol when the homologue is not itself a target.
   - Three species lists disagree: homologies present (13), HGNC whitelist (13), configured `ensembl_species` for name lookup (9). The mismatch is what powers the symbol fallback.
   - `priority` is a positional index into a hardcoded species order, not a biological score, yet the model calls it "Priority score".
   - Paralogues are published beside orthologues; the description says "homologue/ortholog" but the row set also includes `other_paralog`/`within_species_paralog`.
   - Published `isHighConfidence` is a **string** `'1'/'0'`/null in the 26.12 parquet although the model declares `bool | None` (known pre-#411 artifact).
   - The dataset's universe is OT's target universe, not Ensembl's: "for each target" in the description means "for each OT target".

## mouse_phenotype — IMPC phenotypes mapped to human targets

1. **Dataset**: phenotypes of mouse models mapped to human targets [Target]. 210,729 rows.
2. **Assets**: `input/impc/disease_model_summary.csv`; `input/impc/mouse_model.csv` (`model_phenotypes` column); `input/impc/ontology.csv`; `input/impc/gene_gene.csv` (MGI→HGNC); `input/impc/mp.json` (MP OLS export); `input/impc/MGI_Gene_Model_Coord.rpt` (MGI id, marker symbol, mouse Ensembl id); `input/impc/MGI_PhenoGenoMP.rpt` (PMIDs); `input/target/genenames/hgnc_complete_set.tsv`; derived `output/target`.
3. **OT reference**: `mouse_phenotype.py` + `impc_common.py`; `outputs/mouse_phenotype.py`; `schemas/mouse_phenotype.py`.
4. **Grain & identity**: one row = (mouse MGI gene, human target ENSG, MP term); `biologicalModels[]` and `modelPhenotypeClasses[]` aggregated lists. PKs: `targetInModelMgiId`, `targetFromSourceId`, `modelPhenotypeId`.
5. **Semantics**: extract `MP:\d+` ids from `mouse_model.csv`; map MGI → mouse Ensembl (MGI rpt) → HGNC id (`gene_gene.csv`) → human Ensembl (`hgnc_complete_set.tsv`), all inner joins; model metadata (allelic composition, genetic background) from `disease_model_summary.csv`; literature PMIDs per (model, MGI gene) from `MGI_PhenoGenoMP.rpt`; MP "classes" = every direct child of root `MP:0000001` whose `is_a`-subtree contains the term (itself included if it is such a child); group by the six key columns; split rows whose human target is absent from `output/target` to `excluded/mouse_phenotype`.
6. **Absence & coverage**: rows without any human-target mapping dropped; `literature` nullable; `biologicalModelId` null unless the model id matches `MGI:\d+` after splitting on `#`; MP classes nullable only via dropped rows (inner join).
7. **Semantic issues**:
   - The human-target mapping is a **three-hop inner-join chain through HGNC ids**, not a curated orthology decision; MGI genes lacking an HGNC cross-reference vanish silently.
   - "High-level MP classes" are just root-level subtree membership via `is_a` only — the classification policy is implicit in a traversal.
   - Literature PMIDs are duplicated across every phenotype row of the same model+gene: evidence granularity (paper ↔ model+gene) does not match row granularity (paper ↔ phenotype), yet both are published as if row-level.
   - `disease_model_summary.csv` is used purely for model metadata; no disease-model curation is applied despite the filename.
   - Two identity systems share a row: `targetInModelEnsemblId` is the *mouse* Ensembl id from MGI; `targetFromSourceId` is human, reached via HGNC. Nothing marks the asymmetry.
   - `mp.json` is another OLS snapshot — MP version is unpinned in the dataset.

## disease_hpo — "HPO subset" (actually multi-ontology)

1. **Dataset**: Human Phenotype Ontology subset of information included in the Platform [Ontology]. 32,180 rows.
2. **Assets**: `input/disease/hp-full.json` — the OLS *full* export of HPO, which embeds the ontologies HPO imports.
3. **OT reference**: `disease_hpo.py`; `outputs/disease_hpo.py`; `schemas/ontology.py`.
4. **Grain & identity**: one row = one CLASS node; PK `id` in **underscore form** (`HP_0000001`, `CHEBI_10545`). Measured composition: HP 19,894; UBERON 5,642; GO 2,443; CHEBI 1,966; CL 1,187; PATO 571; PR 321; MPATH 75; NBO 64; HsapDv 16.
5. **Semantics**: keep non-deprecated CLASS nodes; `id` = last IRI segment; `name` = `lbl`; `description` = `definition.val`; `dbXRefs` = unique xref values; `parents` = `is_a` edges only; `obsoleteTerms` = the `hasAlternativeId` property values (`:`→`_`).
6. **Absence & coverage**: deprecated nodes dropped; description/dbXRefs/parents/obsoleteTerms nullable; no hierarchy beyond `is_a`; no definition of which ontologies are "in the Platform".
7. **Semantic issues**:
   - **The name lies about scope**: nothing filters to HP; the dataset is every ontology in the OLS full export. "HPO subset" is true only in the sense that these ontologies are imported by HPO. The model's own example row is a CHEBI term.
   - `obsoleteTerms` is derived from `hasAlternativeId` — an alternative id is *not* an obsolete term; this is identity invented from a property, and downstream (`disease_phenotype`) trusts it for term replacement.
   - Underscore id form differs from HPO's canonical colon form; `disease_phenotype` depends on this quirk to join. Two id dialects for the same ontology across the release.
   - `parents` drops every non-`is_a` relation (relationship, part_of) with no documentation.

## disease_phenotype — disease–phenotype associations

1. **Dataset**: clinical signs/symptoms in diseases, "integrated from multiple sources including EFO, MONDO and HPO" [Disease]. 168,445 rows.
2. **Assets**: `input/disease/phenotype.hpoa` (HPO annotation file, version 2026-09-02; OMIM/DECIPHER/ORPHA disease ids); `input/disease/mondo.json` (OLS export); derived `output/disease` (from `input/disease/efo_otar_slim.json`).
3. **OT reference**: `disease_phenotype.py`; `outputs/disease_phenotype.py`.
4. **Grain & identity**: one row = (`disease`, `phenotype`) pair with an `evidence[]` list of structs; PKs `disease` (EFO/MONDO/ORPHA/OMIM id from the disease dataset) and `phenotype` (HP id, underscore form).
5. **Semantics**: parse hpoa; map each `database_id` to disease dataset ids by exploding the disease's `dbXRefs` + `obsoleteXRefs` and inner-joining (one annotation can fan out to several diseases); `phenotype` = `hpo_id` with `:`→`_`; `qualifierNot` = qualifier `NOT`; obsoleted phenotype terms replaced by their current id via the disease index (terms under therapeutic area `EFO_0000651` = "phenotype", `obsoleteTerms`→`id`); group by (disease, phenotype) collecting evidence structs; `frequency`/`onset`/`modifiers`/`references` split on `;`/normalized.
6. **Absence & coverage**: hpoa rows matching no disease dropped; frequency/onset/modifiers/references/qualifier nullable; **every published `evidence.resource` is `'HPO'`** (verified in the output).
7. **Semantic issues**:
   - **The MONDO branch is dead code**: `mondo.json` is parsed and a full MONDO phenotype pipeline (`trim_mondo`) is computed, but the concat that would merge it is commented out; `mondo.json` contributes *nothing* to the published dataset, and the description's claim of "EFO, MONDO and HPO" integration is false. The transformer's own comment says "Abandon all hope, ye who enter here."
   - `evidence.references` holds non-PMID identifiers (`OMIM:615190`, DECIPHER, ORPHA) while the model types them as PubMed references (`Bioregistry('pubmed')`).
   - `frequency` mixes free-text frequencies with HPO frequency-qualifier CURIEs (e.g. `HP_0040281`), normalized to underscores — two meanings in one column.
   - Disease fan-out via xref explosion duplicates evidence across diseases; `evidence.diseaseFromSourceId` is the only trace of the original OMIM/ORPHA id.
   - Obsolete-term replacement applies only to phenotype-area terms — a scope policy buried in a filter (`therapeuticAreas contains EFO_0000651`).
   - `disease` identity is inherited from the disease dataset's xrefs, so this dataset's coverage moves whenever the disease dataset changes — an unstated dependency.

## chemical_probe — chemical probe index

1. **Dataset**: chemical probes and molecular characteristics, resolved to Ensembl target identifiers [Target]. 1,265 rows; 1,248 distinct probes.
2. **Assets**: `input/target/chemicalprobes/probes.xlsx` (sheets PROBES, PROBES TARGETS, COMPOUNDSETS, TARGETS); `input/target/chemicalprobes/probes_links.csv` (pdid → ChEMBL and ~45 other source ids); `intermediate/chembl_molecule` (validates drugIds); derived `output/target` (ENSG resolution).
3. **OT reference**: `chemical_probes.py`; `outputs/chemical_probe.py`; `utils/target.py` (`ensg_lookup`).
4. **Grain & identity**: one row = (probe, target); PKs `targetId` + `drugFromSourceId` (= the source's `pdid`, e.g. `PD016117` — an external id scheme).
5. **Semantics**: read workbook sheets; PROBES TARGETS filtered to organism == `'Homo sapiens'` and gene_name not null/`'-'`; target resolved symbol → UniProt (TARGETS sheet) → ENSG via `output/target` approvedSymbol/proteinIds (inner join; unmapped probes dropped); probe "set" membership read from one-hot workbook columns **whose names contain a space**; `isHighQuality` = membership in the `'High-quality chemical probes'` column; `origin` from the experimental/calculated probe columns with `' probe'` stripped; `'-'`/`'nan'` → null; scores parsed as floats (emulating Spark casts); `drugId` = ChEMBL id from probes_links.csv validated against `intermediate/chembl_molecule`; `urls` from COMPOUNDSETS (http only).
6. **Absence & coverage**: `drugId` null for most probes (not drugs); scores/control nullable; probes without a mappable human target or without any datasource are dropped; MoA is free text split on `;`.
7. **Semantic issues**:
   - Datasource detection is a **column-name convention** (name contains a space); the 17 `PROBES_SETS` names are hardcoded and must match the workbook exactly — a silent single-point-of-failure on spreadsheet formatting.
   - "High-quality chemical probes" is one curated column: probe quality is a publisher judgment with no stated criterion, published as a boolean fact.
   - Scores (`P&D probe-likeness`, `Cells score`, `Organisms score`) are floats of unknown provenance — computed by the probe sources, not by OT, yet published as OT facts.
   - Target resolution through the OT target universe means probes for genes OT does not publish simply disappear; the drop is silent.
   - `targetFromSourceId` mixes gene symbols and UniProt accessions ("as reported by the probe source") — the model says so, but the column has no type marker.

## gene_sets — GO / Reactome / ChEMBL-class gene sets

1. **Dataset**: gene sets for GO terms, Reactome pathways and ChEMBL target classes; each set holds targets annotated to the term **or any descendant** [Target]. 24,439 rows (go 20,883; reactome 2,842; chembl_target_class 714).
2. **Assets**: derived `output/target` (`go`, `pathways`, `targetClass` columns); derived `output/go`; derived `output/reactome`; `input/chembl/chembl.tar.gz` (only the `protein_classification` table of the ChEMBL 37 dump is used).
3. **OT reference**: `gene_sets.py`; `target/chembl_class.py`; `outputs/gene_sets.py`; `schemas/gene_sets.py`.
4. **Grain & identity**: one row = (term `id`, `source`); PKs `id`+`source`; `entityIds` are OT target ENSG ids.
5. **Semantics**: explode target annotations (`target.go[].id`, `target.pathways[].pathwayId`, `target.targetClass[].id`); propagate each annotation to the term and all its ancestors (GO: live terms + ancestors from the go dataset, namespace-restricted; Reactome: ancestors from the reactome dataset; ChEMBL: `parent_id` chain, `class_level > 0`, ancestors via reversed graph traversal); group targets per term.
6. **Absence & coverage**: terms with no annotated target dropped (inner join); obsolete GO terms excluded from hierarchies; ChEMBL root class `1` (Enzyme) has no parents; genes outside the OT target universe are absent.
7. **Semantic issues**:
   - The core claim — "annotated to the term or any descendant" — is an **annotation propagation policy** that exists nowhere in the inputs; it is OT's enrichment decision, and gene sets are not comparable to source-stated memberships.
   - Three different hierarchy implementations (go dataset ancestors, reactome dataset ancestors, ChEMBL parent-chain traversal) with different semantics, published in one column pair (`parentIds`, plus implicit ancestors).
   - `entityIds` carry a `Reference('target','id')` constraint: the dataset's meaning is "OT targets in this set", not "genes in this set".
   - ChEMBL classes are extracted from a 2 GB postgres dump inside a tarball — one table from a relational snapshot; class ids are bare integers (`'1'`, `'2'`…) with no namespace, unlike GO/Reactome ids.
   - Consistency with `go`/`reactome` datasets (same ancestors) is an invariant, not a constraint; nothing checks it.

## enhancer_to_gene — ENCODE rE2G regulatory intervals

1. **Dataset**: genomic regions associated with genes based on epigenetics evidence [Target, Genetics]. 48,799,585 rows.
2. **Assets**: `input/encode/rE2G/datasets/*.bed.gz` (1,458 files — **actually headered TSVs**, the rE2G/Gentropy release of PMID 38014075; columns incl. `#chr`, `class`, `TargetGeneEnsemblID`, `CellType`, `Score`, `normalizedDNase_prom.Feature`, `3DContact.Feature`); `input/encode/rE2G/biosample_mapping.csv` (cell-type name → CL/UBERON id + `confidence` High/Good); `input/chromosome/chromosome.parquet` (contig bounds); derived `output/target` (TSS lookup); derived `output/biosample`.
3. **OT reference**: `enhancer_to_gene.py`; `outputs/enhancer_to_gene.py`; `utils/target.py` (`tss_lut`); `utils/ensembl/queries.py` (`CANONICAL_CHROMOSOMES`).
4. **Grain & identity**: one row = (interval, gene, biosample, study); `intervalId` = MD5 of `chromosome|start|end|geneId|studyId|intervalType` (separator added deliberately — ids differ from Gentropy's own hashes); `studyId` = ENCFF file accession parsed from the filename; `pmid` = hardcoded constant `'38014075'`.
5. **Semantics**: unify column names across files (`#chr`/`chr`; `23`→X, `24`→Y, `M`→MT); biosample name → id via the mapping CSV (left join); `distanceToTss` from target `tss` or strand-aware genomic coordinates (0 for promoter type or when TSS falls inside the interval); `resourceScore` = [DNase, HiC_contacts] from the file's feature columns; nine QC flags computed; rows flagged with the four configured reasons (UNRESOLVED_TARGET, UNKNOWN_BIOSAMPLE, SCORE_OUTSIDE_BOUNDS, UNKNOWN_INTERVAL_TYPE) go to `excluded/enhancer_to_gene`; score bounds [0.6, 1.0] from settings.
6. **Absence & coverage**: `biosampleFromSourceId` always null; intervals whose gene or biosample cannot be resolved are excluded (not published as null-id rows); scores outside bounds excluded; AMBIGUOUS_SCORE / INVALID_CHROMOSOME / INVALID_RANGE / TRANS_CHROMOSOMAL_EFFECT / AMBIGUOUS_INTERVAL_TYPE are flagged but **kept** (not in `invalid_qc_reasons`).
7. **Semantic issues**:
   - **The file extension lies**: `.bed.gz` files are headered TSVs; the format identity exists only in the reader code.
   - The score threshold [0.6, 1.0] and the "which flags exclude" list are settings, i.e. policy without stated justification; the meaning of `Score` (an ABC-style model output) lives only in the Gentropy paper.
   - `biosample_mapping.csv` carries a `confidence` column (High/Good) that the transformer **ignores** — every non-null mapping is accepted identically.
   - `distanceToTss = 0` conflates "interval at the TSS" with "interval typed promoter" — two different claims in one value.
   - `studyId` is an ENCODE *file* accession (ENCFF…), not a study/dataset accession; `datasourceId` is the constant `'E2G'`.
   - Trans-chromosomal intervals are kept with a flag: the published set mixes cis-regulatory claims with possible trans artifacts, distinguished only by `qualityControls`.

## baseline_expression — aggregated expression

1. **Dataset**: aggregated expression from RNA-seq and mass-spec proteomics [Target]. 83,290,030 rows (tabula_sapiens 79.0M; gtex 2.9M; DICE 0.85M; PRIDE 0.50M).
2. **Assets**: `intermediate/baseline_expression/aggregated/{GTEx/tissue, PRIDE/tissue, tabula_sapiens/{celltype,tissue,tissue_celltype}, DICE/celltype}/parquet` — the only expression intermediates the release ships. Derived `output/target`, `output/biosample`. **Missing from the release**: `input/baseline_expression/**` (GTEx `gene_tpm.gct.gz` + sample/subject metadata; PRIDE `MSproteomics/` + tissue mapping; DICE dir + `DICE_ontology_mapping.txt`; `scRNAseq/CxG-tabula_sapiens.h5ad`) and the curated `tissue-parent_mapping.tsv` / `celltype-parent_mapping.tsv`.
3. **OT reference**: `baseline_expression.py` (published step); pyspark `baseline_expression_harmonise.py`, `baseline_expression_specificity.py`, `baseline_expression_aggregate.py` (upstream, inputs absent); `outputs/baseline_expression.py`.
4. **Grain & identity**: one row = (target, datasource, datatype, tissue, celltype, unit); quantiles min/q1/median/q3/max + `distribution_score` + `specificity_score`; parent biosamples per dimension.
5. **Semantics**: upstream (code only, inputs not shipped): per-source harmonisation (GTEx TPM matrix; PRIDE iBAQ restricted to **four hardcoded PXD accessions**; DICE via mapping file; cellxgene pseudobulk sum with `min_cells`/`min_genes`/`aggregation_min_cells` = 5), quartile aggregation, `distribution_score` = share of biosamples with median > **0.5** (hardcoded default), `specificity_score` from CellEX ESMu scores. Published step: concatenate the six aggregated datasets; resolve PRIDE UniProt `targetFromSourceId` → ENSG via target proteinIds (one row per gene; unmapped accessions kept as-is); add curated tissue/celltype parents — by biosample ancestry ranked by ancestor count, else by normalised source-label match against the curated lists (label rewritten to the curated prettified form); validate target/biosample ids (and parents) against the target/biosample indexes incl. obsolete-term aliases; flag INVALID_TARGET / INVALID_BIOSAMPLE → excluded.
6. **Absence & coverage**: celltype vs tissue dimensions nullable per datasource; quantiles nullable; `unit` a closed enum of three values; rows failing validation are excluded with `qualityControls` flags; `targetFromSourceId` nullable.
7. **Semantic issues**:
   - **The curated parent-mapping files are not in the release**, so `tissueBiosampleParentId`/`celltypeBiosampleParentId` cannot be re-derived from shipped assets; the ekatlas graph must treat them as missing inputs or import them from OT.
   - `distribution_score`'s 0.5 median threshold is hardcoded in pyspark — an undocumented threshold published as a score between 0 and 1.
   - `specificity_score` comes from CellEX ESMu — a method named only in a config string; the model description ("measure of how specific") does not say what was computed.
   - PRIDE resolution mixes id spaces: an accession mapping to several genes fans out into several rows (identity duplication), and unmapped accessions remain in `targetId` alongside ENSG ids.
   - Parent assignment by **fuzzy label matching** (lowercase alphanumeric normalisation) and, on ties, "smallest parent id" — identity decisions made by string order.
   - Published source labels are rewritten to curated forms: the provenance of `*BiosampleFromSource` is mixed source/curator.
   - All upstream harmonisation rules (which PXDs, which mappings, which filters) exist only in pipeline code; the aggregated intermediates are the given assets and their lineage is otherwise invisible.

## chembl_bioactivity — ChEMBL 37 measurements

1. **Dataset**: bioactivity measurements from ChEMBL 37 with a pChEMBL value (affinity, inhibition, functional potency) against human protein targets mapped to Ensembl genes; one row per measurement and target; homologue assays included, flagged by confidenceScore; targeted-protein-degradation measurements excluded [Drug, Target]. 2,755,480 rows.
2. **Assets**: `input/chembl/chembl.tar.gz` (ChEMBL 37 `pg_dump` archive, `chembl_37_postgresql.dmp`, ~2 GB; 12 tables read); derived `output/target`, `output/drug_molecule`, `output/drug_mechanism_of_action`.
3. **OT reference**: `chembl_bioactivity.py`; `outputs/chembl_bioactivity.py`; `utils/target.py` (`chembl_accession_lookup`); `postgres.py` (`read_dump_tables`).
4. **Grain & identity**: one row = (`activityId`, `targetId`) — a measurement × credited target; `targetId` = OT ENSG; `drugFromSourceId` = ChEMBL molecule id; `drugId` = OT drug id where the molecule (or its parent) is a drug.
5. **Semantics**: restore tables from the dump; prefilters (logged funnel): human `tax_id` 9606; not `potential_duplicate`; `target_type` contains PROTEIN; has some value/comment/pChEMBL; `assay_type` not in {A, T, P} (ADMET/toxicity/physicochemical); target has ≥1 component mapped to an Ensembl gene (UniProt accession via target proteinIds, or ENSG id); `pchembl_value` not null; modality `Targeted Protein Degradation` excluded. **Credit rule**: a ChEMBL target credits the genes of its binding-site components where a site is recorded on a mapped component, else every mapped gene; `complexFlag` = >1 gene credited. `measurementClass` from `standard_type` (Ki/Kd→affinity; IC50→inhibition; EC50/AC50/XC50/Potency/ED50→functional_potency; unknown type raises); `activityOutcome` from lowercased `activity_comment` (active/not active/inactive/inconclusive, else null); `drugId` via drug_molecule parent resolution (ambiguity raises); `actionTypes` from curated mechanisms of action on the same drug+target; assay description/organism attached to kept rows only; `'UNDEFINED MUTATION'` → null.
6. **Absence & coverage**: `drugId` null for most rows (most tested molecules are not drugs); `activityOutcome` null except ~898k rows (measured: 40.6k affinity, 27.7k inhibition, 830.1k functional_potency); `le`/`lle`, `variantFromSource`, `pubmedId` nullable; homologue assays kept (assay organism may be non-human); guardrails (units must be nM; every pChEMBL type must be known) fail the step rather than filter.
7. **Semantic issues**:
   - The binding-site credit rule is a **domain policy buried in code**: the same measurement lands on different `targetId`s depending on whether ChEMBL happened to record a binding site; `complexFlag` is the only hint.
   - Excluded assay types {A, T, P} and the `potential_duplicate` trust are judgments encoded as constants/lists with a one-line comment, not stated policy.
   - `activityOutcome` is parsed from **free-text depositor comments** by exact lowercased match; its meaning (a fitted potency can come from a curve judged inactive) is documented only in the model description prose.
   - `pchemblValue` is "comparable across measurement types" — a ChEMBL convention, not an OT computation; mixing affinity and potency in one column is an implicit equivalence.
   - `confidenceScore` is the *assay's* ChEMBL confidence, but the dataset description presents it as the flag for homologue assays — the field's meaning shifts between description and data.
   - Three derived-dataset dependencies (target, drug_molecule, drug_mechanism_of_action): the release cannot be rebuilt from the ChEMBL dump alone, and `actionTypes`/`drugId` semantics move with those datasets.
   - `standardMeasurementValue` is always nM by guardrail — a unit invariant enforced by raising, i.e. schema policy, not data cleaning.

---

## Cross-cutting observations for the ekatlas redesign

- **Ontology snapshots are unpinned**: `so`, `disease_hpo`, `mouse_phenotype` (mp.json) all depend on OLS JSON exports whose version is not stated in any dataset; `reactome` and `phenotype.hpoa` carry versions only in file headers/comments.
- **Id dialects**: underscore (`HP_0000001`) vs colon (`HP:0000001`, `OMIM:615190`, `SO:0005854`) forms coexist; `disease_phenotype` depends on the underscore quirk.
- **Name-based identity** appears in: reactome species filter, homology species join, baseline_expression parent matching, chemical_probe organism filter.
- **Dead/misleading declarations**: disease_phenotype's MONDO branch (dead code vs description) and disease_hpo's scope (multi-ontology vs "HPO subset") are the two clearest cases where published meaning contradicts published data.
- **Policy without provenance**: thresholds (0.5 distribution, [0.6,1.0] score bounds), exclusion lists (assay types A/T/P, PXD accessions), and credit/propagation rules all live in code constants; an ekatlas `Meaning`/`Limitation` layer is where they belong.
- **Derived-dataset dependencies**: homology, mouse_phenotype, chemical_probe, gene_sets, enhancer_to_gene, baseline_expression, chembl_bioactivity, disease_phenotype all consume `output/target` (or other outputs) — the graph must model these as relations between declarations, not as source assets.
