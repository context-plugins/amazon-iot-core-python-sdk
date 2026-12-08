from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndBehavior(str, Enum):
    """Specifies the end behavior for all job executions after a job reaches the selected endTime. If endTime is not
    selected when creating the job, then endBehavior does not apply."""

    STOP_ROLLOUT = "STOP_ROLLOUT"
    CANCEL = "CANCEL"
    FORCE_CANCEL = "FORCE_CANCEL"

    __str__ = str.__str__


EndBehaviorOrStr: TypeAlias = Annotated[EndBehavior | str, open_enum_validator(EndBehavior)]
