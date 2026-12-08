from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_io_t_jobs_api import StatusAwsIoTJobsApiOrStr


class JobExecutionState(SdkBaseModel):
    status: Optional[StatusAwsIoTJobsApiOrStr] = UNSET
    """The status of the job execution. Can be one of: "QUEUED", "IN_PROGRESS", "FAILED", "SUCCESS", "CANCELED",
    "TIMED_OUT", "REJECTED", or "REMOVED"."""

    status_details: Optional[dict[str, str]] = Field(default=UNSET, alias="statusDetails")
    """A collection of name/value pairs that describe the status of the job execution. The maximum length of the value
    in the name/value pair is 1,024 characters."""

    version_number: Optional[int] = Field(default=UNSET, alias="versionNumber")
    """The version of the job execution. Job execution versions are incremented each time they are updated by a
    device."""


class JobExecutionStateDict(TypedDict):
    status: NotRequired[StatusAwsIoTJobsApiOrStr]
    status_details: NotRequired[dict[str, str]]
    version_number: NotRequired[int]
