"""The candidate pairs and features the pinned feature matrix states."""

from ekatlas import (
    Claim,
    Contract,
    Definition,
    Field,
    FieldDefinition,
    Limitation,
    Meaning,
    Omitted,
    Purpose,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.l2g_feature_matrix import L2gFeatureMatrix


class L2gFeatureMatrixRows(SourceRelation[L2gFeatureMatrix]):
    options = SourceRelationOptions(
        name="l2g_feature_matrix_rows",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per (credible set, gene) candidate pair the "
                    "pinned feature matrix states"
                ),
                identity=("credibleSetId", "geneId"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State the release's locus-to-gene feature matrix: "
                    "every (credible set, gene) candidate pair the pinned "
                    "matrix states, with the 31 features and the "
                    "protein-coding flag it states for each pair, exactly "
                    "as the feature step stated them.",
                    limitations=(
                        Limitation(
                            "The matrix states no identifier of its own: "
                            "the pair is the declared key from the "
                            "matrix's grain — no two rows state one pair "
                            "— and the release's published dataset keys "
                            "its rows by the same pair.",
                        ),
                        Limitation(
                            "The matrix states no empty cell: the feature "
                            "step fills absent values with 0.0, so a zero "
                            "conflates an absent signal with absent data "
                            "in every feature column and cannot be read "
                            "as evidence of no signal.",
                        ),
                        Limitation(
                            "The matrix states the 31 features as named "
                            "columns in its own order; the trained model "
                            "consumed them in a configured order the "
                            "mirror does not state, and the column order "
                            "carries no contract.",
                        ),
                        Limitation(
                            "The features are the maxima, means, counts "
                            "and distances the feature step derived from "
                            "the release's published colocalisation, "
                            "credible-set, interaction, interval, study, "
                            "target and variant outputs — including the "
                            "confidence values, though the pinned "
                            "validated index states no confidence class "
                            "— and the matrix states their values, not "
                            "the signals behind them.",
                        ),
                        Limitation(
                            "The matrix states no verdict: no score, no "
                            "threshold and no explanation — the published "
                            "dataset's score, SHAP values and 0.05 "
                            "survival cut are the trained model's "
                            "outputs, and the model is a binary artifact "
                            "this mirror does not re-run.",
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one (credible set, gene) candidate "
                        "pair; no two rows state one pair."
                    ),
                    Claim(
                        "Every stated pair names a credible-set identifier "
                        "and an Ensembl gene identifier; no cell of the "
                        "matrix is empty."
                    ),
                    Claim(
                        "The protein-coding flag is 0 or 1 on every row, "
                        "and the confidence value is 0.0, 0.25, 0.5, 0.75 "
                        "or 1.0 on every row."
                    ),
                    Claim(
                        "Every stated credible-set identifier belongs to "
                        "the pinned validated credible-set index and "
                        "states a GWAS study."
                    ),
                ),
            ),
        ),
    )

    gene_id: Field[str] = field(
        name="geneId",
        definition=FieldDefinition(
            value=(
                "The Ensembl gene identifier the matrix states for the "
                "pair's gene."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    credible_set_id: Field[str] = field(
        name="credibleSetId",
        definition=FieldDefinition(
            value=(
                "The identifier the matrix states for the pair's credible "
                "set: the key the pinned validated credible-set index "
                "states for the set."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    credible_set_confidence: Field[float] = field(
        name="credibleSetConfidence",
        definition=FieldDefinition(
            value=(
                "The confidence the matrix states for the pair's credible "
                "set, as the feature step's own 0.0, 0.25, 0.5, 0.75 or "
                "1.0 scale; the pinned validated index states no "
                "confidence class on any set."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    distance_footprint_mean: Field[float] = field(
        name="distanceFootprintMean",
        definition=FieldDefinition(
            value=(
                "The mean footprint distance the matrix states for the "
                "pair; the matrix states the value, not the distances "
                "behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    distance_footprint_mean_neighbourhood: Field[float] = field(
        name="distanceFootprintMeanNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the mean footprint distance "
                "the matrix states for the pair; the matrix states the "
                "value, not what it aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    distance_sentinel_footprint: Field[float] = field(
        name="distanceSentinelFootprint",
        definition=FieldDefinition(
            value=(
                "The sentinel-footprint distance the matrix states for "
                "the pair; the matrix states the value, not the "
                "distances behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    distance_sentinel_footprint_neighbourhood: Field[float] = field(
        name="distanceSentinelFootprintNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the sentinel-footprint "
                "distance the matrix states for the pair; the matrix "
                "states the value, not what it aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    distance_sentinel_tss: Field[float] = field(
        name="distanceSentinelTss",
        definition=FieldDefinition(
            value=(
                "The distance from the set's sentinel variant to a gene's "
                "transcription start site the matrix states for the pair; "
                "the matrix states the value, not the distances behind "
                "it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    distance_sentinel_tss_neighbourhood: Field[float] = field(
        name="distanceSentinelTssNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the sentinel-to-TSS distance "
                "the matrix states for the pair; the matrix states the "
                "value, not what it aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    distance_tss_mean: Field[float] = field(
        name="distanceTssMean",
        definition=FieldDefinition(
            value=(
                "The mean transcription-start-site distance the matrix "
                "states for the pair; the matrix states the value, not "
                "the distances behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    distance_tss_mean_neighbourhood: Field[float] = field(
        name="distanceTssMeanNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the mean TSS distance the "
                "matrix states for the pair; the matrix states the value, "
                "not what it aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    e2g_mean: Field[float] = field(
        name="e2gMean",
        definition=FieldDefinition(
            value=(
                "The e2g mean the matrix states for the pair; the matrix "
                "states the value, not the signals behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    e2g_mean_neighbourhood: Field[float] = field(
        name="e2gMeanNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the e2g mean the matrix "
                "states for the pair; the matrix states the value, not "
                "what it aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    eqtl_coloc_clpp_maximum: Field[float] = field(
        name="eQtlColocClppMaximum",
        definition=FieldDefinition(
            value=(
                "The maximum eQTL colocalisation CLPP score the matrix "
                "states for the pair; the matrix states the maximum, not "
                "the colocalising pairs behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    eqtl_coloc_clpp_maximum_neighbourhood: Field[float] = field(
        name="eQtlColocClppMaximumNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the maximum eQTL "
                "colocalisation CLPP score the matrix states for the "
                "pair; the matrix states the value, not what it "
                "aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    eqtl_coloc_h4_maximum: Field[float] = field(
        name="eQtlColocH4Maximum",
        definition=FieldDefinition(
            value=(
                "The maximum eQTL colocalisation H4 posterior the matrix "
                "states for the pair; the matrix states the maximum, not "
                "the colocalising pairs behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    eqtl_coloc_h4_maximum_neighbourhood: Field[float] = field(
        name="eQtlColocH4MaximumNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the maximum eQTL "
                "colocalisation H4 posterior the matrix states for the "
                "pair; the matrix states the value, not what it "
                "aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    gene_count_500kb: Field[float] = field(
        name="geneCount500kb",
        definition=FieldDefinition(
            value=(
                "The count of genes within 500 kb the matrix states for "
                "the pair; the matrix states the count, not the genes "
                "behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    pqtl_coloc_clpp_maximum: Field[float] = field(
        name="pQtlColocClppMaximum",
        definition=FieldDefinition(
            value=(
                "The maximum pQTL colocalisation CLPP score the matrix "
                "states for the pair; the matrix states the maximum, not "
                "the colocalising pairs behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    pqtl_coloc_clpp_maximum_neighbourhood: Field[float] = field(
        name="pQtlColocClppMaximumNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the maximum pQTL "
                "colocalisation CLPP score the matrix states for the "
                "pair; the matrix states the value, not what it "
                "aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    pqtl_coloc_h4_maximum: Field[float] = field(
        name="pQtlColocH4Maximum",
        definition=FieldDefinition(
            value=(
                "The maximum pQTL colocalisation H4 posterior the matrix "
                "states for the pair; the matrix states the maximum, not "
                "the colocalising pairs behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    pqtl_coloc_h4_maximum_neighbourhood: Field[float] = field(
        name="pQtlColocH4MaximumNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the maximum pQTL "
                "colocalisation H4 posterior the matrix states for the "
                "pair; the matrix states the value, not what it "
                "aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    protein_gene_count_500kb: Field[float] = field(
        name="proteinGeneCount500kb",
        definition=FieldDefinition(
            value=(
                "The count of protein-coding genes within 500 kb the "
                "matrix states for the pair; the matrix states the count, "
                "not the genes behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    sqtl_coloc_clpp_maximum: Field[float] = field(
        name="sQtlColocClppMaximum",
        definition=FieldDefinition(
            value=(
                "The maximum sQTL colocalisation CLPP score the matrix "
                "states for the pair; the matrix states the maximum, not "
                "the colocalising pairs behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    sqtl_coloc_clpp_maximum_neighbourhood: Field[float] = field(
        name="sQtlColocClppMaximumNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the maximum sQTL "
                "colocalisation CLPP score the matrix states for the "
                "pair; the matrix states the value, not what it "
                "aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    sqtl_coloc_h4_maximum: Field[float] = field(
        name="sQtlColocH4Maximum",
        definition=FieldDefinition(
            value=(
                "The maximum sQTL colocalisation H4 posterior the matrix "
                "states for the pair; the matrix states the maximum, not "
                "the colocalising pairs behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    sqtl_coloc_h4_maximum_neighbourhood: Field[float] = field(
        name="sQtlColocH4MaximumNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the maximum sQTL "
                "colocalisation H4 posterior the matrix states for the "
                "pair; the matrix states the value, not what it "
                "aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    trans_pqtl_coloc_h4_maximum: Field[float] = field(
        name="transPQtlColocH4Maximum",
        definition=FieldDefinition(
            value=(
                "The maximum trans-pQTL colocalisation H4 posterior the "
                "matrix states for the pair; the matrix states the "
                "maximum, not the colocalising pairs behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    trans_pqtl_coloc_h4_maximum_neighbourhood: Field[float] = field(
        name="transPQtlColocH4MaximumNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the maximum trans-pQTL "
                "colocalisation H4 posterior the matrix states for the "
                "pair; the matrix states the value, not what it "
                "aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    vep_maximum: Field[float] = field(
        name="vepMaximum",
        definition=FieldDefinition(
            value=(
                "The maximum VEP value the matrix states for the pair; "
                "the matrix states the value, not the consequences behind "
                "it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    vep_maximum_neighbourhood: Field[float] = field(
        name="vepMaximumNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the maximum VEP value the "
                "matrix states for the pair; the matrix states the value, "
                "not what it aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    vep_mean: Field[float] = field(
        name="vepMean",
        definition=FieldDefinition(
            value=(
                "The mean VEP value the matrix states for the pair; the "
                "matrix states the value, not the consequences behind it."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    vep_mean_neighbourhood: Field[float] = field(
        name="vepMeanNeighbourhood",
        definition=FieldDefinition(
            value=(
                "The neighbourhood variant of the mean VEP value the "
                "matrix states for the pair; the matrix states the value, "
                "not what it aggregates."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )
    is_protein_coding: Field[int] = field(
        name="isProteinCoding",
        definition=FieldDefinition(
            value=(
                "The protein-coding flag the matrix states for the pair's "
                "gene: 1 where the matrix states the gene protein-coding, "
                "0 where it does not."
            ),
            null_meaning=(
                "The matrix states no empty cell in this column: the "
                "feature step's fill leaves a value on every row."
            ),
        ),
        meaning=Omitted,
    )