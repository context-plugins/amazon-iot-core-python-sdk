from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTJobsApi(str, Enum):
    """The status of the job execution. Can be one of: "QUEUED", "IN_PROGRESS", "FAILED", "SUCCESS", "CANCELED",
    "TIMED_OUT", "REJECTED", or "REMOVED"."""

    QUEUED = "QUEUED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"
    REJECTED = "REJECTED"
    REMOVED = "REMOVED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


StatusAwsIoTJobsApiOrStr: TypeAlias = Annotated[StatusAwsIoTJobsApi | str, open_enum_validator(StatusAwsIoTJobsApi)]
