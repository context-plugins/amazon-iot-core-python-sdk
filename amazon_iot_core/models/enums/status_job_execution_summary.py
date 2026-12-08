from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusJobExecutionSummary(str, Enum):
    """The status of the job execution."""

    QUEUED = "QUEUED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"
    REJECTED = "REJECTED"
    REMOVED = "REMOVED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


StatusJobExecutionSummaryOrStr: TypeAlias = Annotated[
    StatusJobExecutionSummary | str, open_enum_validator(StatusJobExecutionSummary)
]
