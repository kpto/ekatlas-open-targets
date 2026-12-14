"""The drug family's composition fragment.

Owned by this family's author: the drug family adds the lower-text value
operation its name-based drug resolution joins on, the greatest-accession
row operation its molecule-name lookup composes, and the JSON Lines adapter
that decodes the ClinPGx annotation file the shipped JSON scan cannot.
"""

from collections.abc import Mapping

from project.expression.lower_text import LOWER_TEXT
from project.modules.greatest_accession_by_name import (
    GreatestAccessionByNameEmitter,
)
from project.modules.jsonl_records import (
    JsonlRecordsExecutor,
    JsonlRecordsPlanner,
)
from project.modules.lower_text_emitter import LowerTextEmitter

OPERATIONS = (LOWER_TEXT,)

OPERATOR_EMITTERS = (LowerTextEmitter(),)

ROW_SOURCE_ROUTES: Mapping[str, object] = {
    "greatest_accession_by_name": GreatestAccessionByNameEmitter(),
}

PLANNERS = (JsonlRecordsPlanner(),)

EXECUTORS = (JsonlRecordsExecutor(),)
