from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusJobSummary(str, Enum):
    """The job summary status."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    DELETION_IN_PROGRESS = "DELETION_IN_PROGRESS"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


StatusJobSummaryOrStr: TypeAlias = Annotated[StatusJobSummary | str, open_enum_validator(StatusJobSummary)]
