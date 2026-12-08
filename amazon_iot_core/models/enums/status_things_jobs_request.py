from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusThingsJobsRequest(str, Enum):
    """The new status for the job execution (IN_PROGRESS, FAILED, SUCCESS, or REJECTED). This must be specified on every
    update."""

    QUEUED = "QUEUED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"
    REJECTED = "REJECTED"
    REMOVED = "REMOVED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


StatusThingsJobsRequestOrStr: TypeAlias = Annotated[
    StatusThingsJobsRequest | str, open_enum_validator(StatusThingsJobsRequest)
]
