"""The candidate links the pinned rE2G files state.

The files state no row identity of their own, so this relation states no
contract; the candidate-link relation that declares the composition it keys
on carries the contract.
"""

from ekatlas import (
    Field,
    FieldDefinition,
    Omitted,
    SourceRelation,
    SourceRelationOptions,
    field,
)

from project.asset.encode_re2g import EncodeRe2G


class EncodeRe2gRows(SourceRelation[EncodeRe2G]):
    options = SourceRelationOptions(
        name="encode_re2g_rows",
        contract=Omitted,
    )

    chromosome: Field[str] = field(
        name="#chr",
        definition=FieldDefinition(
            value=(
                "The interval's chromosome in the spelling the file "
                "states: chr1 to chr22 or chrX, measured — the file "
                "states no Y or MT chromosome."
            ),
            null_meaning="The file states no chromosome for this row.",
        ),
        meaning=Omitted,
    )
    start: Field[int] = field(
        definition=FieldDefinition(
            value=(
                "The interval's start coordinate as the file states it."
            ),
            null_meaning="The file states no start for this row.",
        ),
        meaning=Omitted,
    )
    end: Field[int] = field(
        definition=FieldDefinition(
            value="The interval's end coordinate as the file states it.",
            null_meaning="The file states no end for this row.",
        ),
        meaning=Omitted,
    )
    interval_name: Field[str] = field(
        name="name",
        definition=FieldDefinition(
            value=(
                "The interval's name as the file states it: the "
                "chromosome:start-end spelling of the row's own interval."
            ),
            null_meaning="The file states no name for this row.",
        ),
        meaning=Omitted,
    )
    interval_class: Field[str] = field(
        name="class",
        definition=FieldDefinition(
            value=(
                "The interval's type as the file states it: genic, "
                "intergenic or promoter, measured — exactly the three."
            ),
            null_meaning="The file states no interval type for this row.",
        ),
        meaning=Omitted,
    )
    target_gene_symbol: Field[str] = field(
        name="TargetGene",
        definition=FieldDefinition(
            value=(
                "The gene symbol the file states for the link's gene — a "
                "label, not an identifier: the pinned files state one "
                "Ensembl identifier under a second symbol in some rows."
            ),
            null_meaning="The file states no gene symbol for this row.",
        ),
        meaning=Omitted,
    )
    target_gene_ensembl_id: Field[str] = field(
        name="TargetGeneEnsemblID",
        definition=FieldDefinition(
            value=(
                "The gene's Ensembl identifier as the file states it."
            ),
            null_meaning="The file states no gene identifier for this row.",
        ),
        meaning=Omitted,
    )
    target_gene_tss: Field[int] = field(
        name="TargetGeneTSS",
        definition=FieldDefinition(
            value=(
                "The gene's transcription-start-site coordinate as the "
                "file states it."
            ),
            null_meaning="The file states no TSS coordinate for this row.",
        ),
        meaning=Omitted,
    )
    is_self_promoter: Field[bool] = field(
        name="isSelfPromoter",
        definition=FieldDefinition(
            value=(
                "Whether the file states the link's gene as a promoter of "
                "the interval."
            ),
            null_meaning=(
                "The file states no self-promoter flag for this row."
            ),
        ),
        meaning=Omitted,
    )
    cell_type: Field[str] = field(
        name="CellType",
        definition=FieldDefinition(
            value=(
                "The biosample's name as the file states it — the release "
                "resolves these names to Cell Line or Uberon identifiers; "
                "this slice states the names only."
            ),
            null_meaning="The file states no biosample for this row.",
        ),
        meaning=Omitted,
    )
    distance_to_tss_feature: Field[float] = field(
        name="distanceToTSS.Feature",
        definition=FieldDefinition(
            value=(
                "The distance from the interval to the gene's TSS as the "
                "file's own feature states it; the release recomputes a "
                "distance of its own from target coordinates."
            ),
            null_meaning="The file states no distance feature for this row.",
        ),
        meaning=Omitted,
    )
    normalized_dnase_prom_feature: Field[float] = field(
        name="normalizedDNase_prom.Feature",
        definition=FieldDefinition(
            value=(
                "The normalized DNase promoter signal the file's own "
                "feature states for the interval."
            ),
            null_meaning=(
                "The file states no DNase promoter feature for this row."
            ),
        ),
        meaning=Omitted,
    )
    three_d_contact_feature: Field[float] = field(
        name="3DContact.Feature",
        definition=FieldDefinition(
            value=(
                "The three-dimensional contact signal the file's own "
                "feature states for the interval-gene pair."
            ),
            null_meaning=(
                "The file states no 3D contact feature for this row."
            ),
        ),
        meaning=Omitted,
    )
    abc_score_feature: Field[float] = field(
        name="ABC.Score.Feature",
        definition=FieldDefinition(
            value=(
                "The activity-by-contact score the file's own feature "
                "states for the interval-gene pair."
            ),
            null_meaning="The file states no ABC score feature for this row.",
        ),
        meaning=Omitted,
    )
    num_candidate_enh_gene_feature: Field[int] = field(
        name="numCandidateEnhGene.Feature",
        definition=FieldDefinition(
            value=(
                "The candidate enhancer-gene count the file's own feature "
                "states for the interval."
            ),
            null_meaning=(
                "The file states no candidate enhancer-gene count for "
                "this row."
            ),
        ),
        meaning=Omitted,
    )
    num_tss_enh_gene_feature: Field[int] = field(
        name="numTSSEnhGene.Feature",
        definition=FieldDefinition(
            value=(
                "The TSS enhancer-gene count the file's own feature "
                "states for the interval."
            ),
            null_meaning=(
                "The file states no TSS enhancer-gene count for this row."
            ),
        ),
        meaning=Omitted,
    )
    sum_nearby_enhancers_feature: Field[float] = field(
        name="sumNearbyEnhancers.Feature",
        definition=FieldDefinition(
            value=(
                "The summed nearby-enhancer signal the file's own feature "
                "states for the interval."
            ),
            null_meaning=(
                "The file states no nearby-enhancer feature for this row."
            ),
        ),
        meaning=Omitted,
    )
    ubiquitous_expressed_gene_feature: Field[bool] = field(
        name="ubiquitousExpressedGene.Feature",
        definition=FieldDefinition(
            value=(
                "Whether the file's own feature flags the gene as "
                "ubiquitously expressed."
            ),
            null_meaning=(
                "The file states no ubiquitous-expression feature for "
                "this row."
            ),
        ),
        meaning=Omitted,
    )
    score: Field[float] = field(
        name="Score",
        definition=FieldDefinition(
            value=(
                "The candidate link's model score as the file states it: "
                "the release's ABC-style prediction output; its meaning "
                "lives in the source release's own description, which the "
                "files do not restate."
            ),
            null_meaning="The file states no score for this row.",
        ),
        meaning=Omitted,
    )
    file_accession: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The ENCODE file accession the row's pinned file carries "
                "as its own name: the decoder states the name stem, which "
                "the release's download manifest confirms is the file's "
                "accession. The files state no accession inside their "
                "rows."
            ),
            null_meaning=(
                "The decoder states no accession for this row; it fails "
                "rather than publish one."
            ),
        ),
        meaning=Omitted,
    )