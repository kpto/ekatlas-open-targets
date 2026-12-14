# Coverage matrix — otp-26.12 re-derivation vs published release

Comparative-study artifact: every release dataset × published count × the
graph's declared count × verdict. Declared counts are the graph's own build
(meta_graph.json / bindings); published counts are reference-only. Verdicts:
**exact** (identical count, id set verified or count-equal), **subset** (graph
asserts fewer, shortfall declared), **superset** (graph asserts more,
over-assertion declared), **grain** (different declared grain, measured),
**asset** (pinned input/intermediate taken as given), **blocked** (credential /
format / corpus / staging / derivation), **in-flight** (batch running).

Ledger pointers are journal event ids; findings carry the semantic issues.

## Entities and namespaces

| dataset | published | declared | verdict | notes |
|---|---|---|---|---|
| target | 78,733 | 78,733 | **exact** | canonical-chromosome Ensembl universe |
| disease | 46,288 | 46,278 | **subset** | 10-term gap: reference's ancestor + measurement guards undeclared (finding 5dd04986); published ⊆ declared, 0 false claims |
| variant | 8,518,109 | 8,519,647 | **superset** | +1,538: release inclusion validation not re-run; VEP/predictor annotation absent (assets fetched; VEP run out of scope) |
| transcript | 644,292 | 644,292 | **exact** | |
| drug_molecule | 19,402 | 16,037 | **subset** | 3 of 4 code criteria; prose-vs-code is_drug divergence (finding c9698e77) |
| chembl_molecule | (intermediate) | — | **asset** | pinned intermediate consumed by the drug slice |
| chembl_bioactivity | 2,755,480 | 2,747,958 | **subset** | −7,522 = declared resolution-path difference (Ensembl 116 Uniprot_gn links vs release proteinIds incl. obsolete UniProt); identity `activity_id\|target_id` measured 0 duplicates; funnel restated as a declared step; decoded from the pinned PGDMP via user-local portable pg_restore |
| biosample | 35,594 | 35,594 | **exact** | ranked uberon→efo→CL merge, cell-root scoping declared |
| disease_hpo | 32,180 | 32,180 | **exact** | name-vs-content divergence stated |
| disease_phenotype | 168,445 | 144,654 | **subset** | donated obsolete xrefs + ORPHA/`Orphanet:` spelling mismatch (116k rows) stated |
| homology | 3,817,240 | 3,817,240 | **exact** | 13-species whitelist substantive; symbol invention not reproduced |
| mouse_phenotype | 187,694 | 67,242 | **grain** | model-grain declared; per-term grain unreachable (.rpt files fail readers) |
| study | 3,969,781 | — | **blocked** | staging outputs behind GCP auth (open-targets-eu-dev) |

## Ontologies and annotations

| dataset | published | declared | verdict | notes |
|---|---|---|---|---|
| so | 2,620 | 2,620 | **exact** | SO_/SO: CURIE dialect divergence declared |
| go | 48,340 | 48,340 | **exact** | OBO stanza decoder; obsolete kept as release keeps |
| reactome | 2,889 | 2,889 | **exact** | +2,905 stated parent→child edges; transitive closure not derived |
| gene_sets | 24,439 | 20,650 | **subset** | GO (goa gaf, 1,289 NOT\| negatives excluded) + Reactome + ChEMBL thirds (576 directly-annotated classes vs 714 propagated rows — propagation not re-derived) |
| target_essentiality | 18,453 | 18,421 | **subset** | 13 unresolvable DepMap labels |
| target_tractability | 528,332 | 528,332 | **exact** | 11 off-canon genes = release's drops (set equality verified) |
| target_safety_event | 4,387 | 3,155 | **subset** | harmonisation/dedup + ClinPGx integration shortfalls |
| target_prioritisation | 78,733 | 596 | **grain** | inputs carry no target keys; 18-feature composite non-re-derivable |
| enhancer_to_gene | 48,799,585 | 49,621,622 | **superset** | +822,037 release exclusions not restated; release MD5 id repeats 2,246× (finding 56dc0c19) |
| baseline_expression | 83,290,030 | 83,628,728 | **superset** | +338,698 identifier-validation exclusions; released 6-field grain collides (GTEx 58,988 + PRIDE 8,030) — declared 8-col identity measured unique |

## Evidence streams

| dataset | published | declared | verdict | notes |
|---|---|---|---|---|
| evidence_intogen | 4,223 | 4,478 | **superset** | mappings not re-run; SAMPLES/TOTAL_SAMPLES meaning collision stated |
| evidence_gene2phenotype | 4,905 | 3,856 | **subset** | distinct g2p entries; release's own indexes not re-run |
| evidence_eva | 3,670,754 | 4,219,185 | **superset** | no score column in source; release scoring not restated |
| evidence_eva_somatic | 8,875 | 9,611 | **superset** | file's own datasourceId split |
| evidence_uniprot_variants | 34,765 | 39,844 | **superset** | distinct identifiers |
| evidence_genomics_england | 43,053 | 31,665 | **subset** | phenotype-split grain |
| evidence_crispr | 517 | 713 | **superset** | pre-mapped ProjectScore |
| evidence_cancer_biomarkers | 1,302 | 1,441 | **superset** | |
| evidence_cancer_gene_census | 74,341 | 82,074 | **superset** | resourceScore provenance undocumented |
| evidence_impc | 893,414 | 5,219,733 | **superset** | model-grain; release cutoff-41 + dedup + human mapping not re-run |
| evidence_gene_burden | 55,959 | 9,027,551 | **superset** | FinnGen raw burden-test grain; AZ/Genebass skipped (volume) |
| evidence_clingen | 4,106 | 3,733 | **subset** | snapshot drift + excluded/ unshipped; Refuted-on-same-footing stated |
| evidence_orphanet | 6,784 | 8,503 | **superset** | every association stated; release's 6 exclusions + 0.5 policy not restated |
| evidence_reactome | 10,749 | 11,492 | **superset** | order-dependent array excluded from key |
| evidence_uniprot_literature | 6,396 | 7,697 | **superset** | label-load-bearing composition (60 collision groups) |
| evidence_expression_atlas | 238,857 | 242,545 | **superset** | unstated 0.05 ceiling + [62,100] floor stated |
| evidence_gwas_credible_sets | — | — | **blocked** | study index behind GCP auth; candidate universe declared as l2g_prediction |
| evidence_europepmc | — | — | **blocked** | literature corpus absent |
| evidence_clinical_precedence | — | — | **blocked** | no pinned raw input |
| evidence_crispr_screen | 21,631 | 479,513 | **superset** | all hit calls stated as-is; release's Positive/Negative-Hit filter + 23-study mapping + disease expansion quantified in binding; filename-borne identity declarable (re2g precedent); 32-group collapse, no tie-breaker stated |

## Associations and model views

| dataset | published | declared | verdict | notes |
|---|---|---|---|---|
| association_overall_direct | 4,367,603 | 6,472 edges | **subset** | 2 of ~20 datasources scored; propagation upward (verified) |
| association_overall_indirect | 11,684,065 | 60,732 edges | **subset** | is_a-only reflexive closure, coalesced-scoped |
| association_by_datasource_direct/indirect | ~20 datasources | 6,474 triples | **subset** | intogen + gene2phenotype only |
| association_by_datatype_* | — | — | **declared absent** | neither source states datatypeId; partition would add nothing |
| credible_set | 5,985,854 | 5,985,854 | **exact** | post-validation annotation (confidence, controls, rescaling) not re-run |
| credible_set_variant | 141,221,750 | 141,221,750 | **exact** | full-volume edges, 15 statistics as properties |
| l2g_prediction | 3,897,376 | 61,590,763 | **grain** | feature universe declared; model execution (P(effector), SHAP, 0.05 cut) out of scope |
| colocalisation | 312,369,386 | — | **blocked** | staging DAG; no raw assets |

## Interaction, clinical, drug family

| dataset | published | declared | verdict | notes |
|---|---|---|---|---|
| interaction | 12,067,375 | 11,613,440 | **subset** | no reverse duplication; direction stated |
| interaction_evidence | 22,620,749 | 21,770,215 | **subset** | release PK not restated |
| clinical_report | 237,073 | 298,982 | **superset** | 3 of 6 providers; EMA/PMDA/AACT-registry unreadable; FDA filter unstated |
| clinical_indication | 67,972 | 52,161 | **subset** | no max-stage/QC policy in staged assets |
| clinical_target | 17,280 | 10,759 | **subset** | derived from the graph's OWN MoA + study-mapping relations; stage-rank/QC policy not re-derived; 7,716 pairs lack mapping links |
| drug_mechanism_of_action | 8,526 | 10,890 | **superset** | ungated candidates; release gate visible only in kept view |
| pharmacogenomics | 33,485 | 41,684 | **superset** | declared grain difference (no variant explosion) |
| pharmacovigilance | — | — | **blocked** | input/openfda absent |
| drug_warning | 2,009 | 2,009 | **exact** | ids/fields/references verified against the mirror; raw 2,304 merge to 2,009 under the declared dedup (lowest warning_id per group) |
| chemical_probe | 1,265 rows / 1,248 probes | 1,244 pairs | **subset** | xlsx zip+XML adapter; symbol→ENSG path stated; UniProt fan-out (17 probes) not re-derivable |
| literature_entity_lut | — | — | **blocked** | corpus absent + private export |
| literature_vector | — | — | **blocked** | corpus absent (model shipped, corpus not) |

## The study's standing findings (pointer list)

Identity invented from names/coordinates/labels (variant md5, sha1-over-labels
evidence ids, disease label collisions, release MD5 intervalId ×2,246 repeats);
policy in code/config never in the release (priority table, fan-out cap 40,
weights 0.2/0.5/1.0, top-50 cap, score floors 0.01/0.5/1.0, is_drug 4-way OR,
WITHDRAWAL→APPROVAL folding); meaning only in prose (variantDescription,
qualityControls, stale target description, dead ontology.leaf); inconsistent
absence handling ([] vs null vs row-exclusion vs tombstone-less drops);
upward-only indirect propagation (verified); post-validation annotation layer
invisible in intermediates (credible_set, baseline_expression); mixed-provenance
asset directory (input/ mixes raw and staging outputs, undeclared).