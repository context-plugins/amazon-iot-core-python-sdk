from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusJobExecution(str, Enum):
    """The status of the job execution (IN_PROGRESS, QUEUED, FAILED, SUCCEEDED, TIMED_OUT, CANCELED, or REJECTED)."""

    QUEUED = "QUEUED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"
    REJECTED = "REJECTED"
    REMOVED = "REMOVED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


StatusJobExecutionOrStr: TypeAlias = Annotated[StatusJobExecution | str, open_enum_validator(StatusJobExecution)]
