"""The gene-pathway annotations the pinned Reactome annotation file states."""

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

from project.asset.reactome_gene_annotations import ReactomeGeneAnnotations


class ReactomeGeneAnnotations(SourceRelation[ReactomeGeneAnnotations]):
    options = SourceRelationOptions(
        name="reactome_gene_annotations",
        contract=Contract(
            definition=Definition(
                grain=(
                    "one row per gene-pathway annotation the pinned file "
                    "states, across every species it covers"
                ),
                identity=("gene_id", "pathway_id", "evidence_code"),
            ),
            meaning=Meaning(
                purpose=Purpose(
                    "State every gene-pathway annotation the pinned "
                    "Reactome annotation export makes: the gene, the "
                    "pathway, the pathway's stated name and URL, the "
                    "evidence code and the species, as the file states "
                    "them.",
                    limitations=(
                        Limitation(
                            "The gene column mixes Ensembl identifier "
                            "schemes: most rows name a gene by an Ensembl "
                            "gene identifier, some by another Ensembl "
                            "scheme, and the file states no scheme marker "
                            "— scoping to one scheme is a derived "
                            "decision, not the file's."
                        ),
                        Limitation(
                            "The evidence code is the annotation export's "
                            "own (TAS, IEA and the others it states); "
                            "nothing here grades it."
                        ),
                    ),
                ),
                claims=(
                    Claim(
                        "One row is one gene-pathway annotation; no two "
                        "rows share the gene, pathway and evidence-code "
                        "composition, measured over the 1,349,715 rows the "
                        "file states."
                    ),
                ),
            ),
        ),
    )

    gene_id: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The gene identifier the file states for the annotation — "
                "an Ensembl gene identifier on most rows, another Ensembl "
                "scheme on others, with no scheme marker."
            ),
            null_meaning="The file states no gene identifier.",
        ),
        meaning=Omitted,
    )
    pathway_id: Field[str] = field(
        definition=FieldDefinition(
            value="The Reactome pathway identifier the annotation is to.",
            null_meaning="The file states no pathway identifier.",
        ),
        meaning=Omitted,
    )
    pathway_url: Field[str] = field(
        definition=FieldDefinition(
            value="The pathway browser URL the file states for the pathway.",
            null_meaning="The file states no pathway URL.",
        ),
        meaning=Omitted,
    )
    pathway_name: Field[str] = field(
        definition=FieldDefinition(
            value="The pathway name the file states for the annotation.",
            null_meaning="The file states no pathway name.",
        ),
        meaning=Omitted,
    )
    evidence_code: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The evidence code the annotation export assigns: TAS, IEA "
                "and the other codes the file states."
            ),
            null_meaning="The file states no evidence code.",
        ),
        meaning=Omitted,
    )
    species: Field[str] = field(
        definition=FieldDefinition(
            value=(
                "The species the annotated gene belongs to, as the file "
                "names it; the file covers every species it annotates."
            ),
            null_meaning="The file states no species.",
        ),
        meaning=Omitted,
    )
