from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_io_t_jobs_api import StatusAwsIoTJobsApiOrStr


class DataJobsIotJobExecution(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier you assigned to this job when it was created."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing that is executing the job."""

    status: Optional[StatusAwsIoTJobsApiOrStr] = UNSET
    """The status of the job execution. Can be one of: "QUEUED", "IN_PROGRESS", "FAILED", "SUCCESS", "CANCELED",
    "TIMED_OUT", "REJECTED", or "REMOVED"."""

    status_details: Optional[dict[str, str]] = Field(default=UNSET, alias="statusDetails")
    """A collection of name/value pairs that describe the status of the job execution. The maximum length of the value
    in the name/value pair is 1,024 characters."""

    queued_at: Optional[int] = Field(default=UNSET, alias="queuedAt")
    """The time, in seconds since the epoch, when the job execution was enqueued."""

    started_at: Optional[int] = Field(default=UNSET, alias="startedAt")
    """The time, in seconds since the epoch, when the job execution was started."""

    last_updated_at: Optional[int] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time, in seconds since the epoch, when the job execution was last updated."""

    approximate_seconds_before_timed_out: Optional[int] = Field(default=UNSET, alias="approximateSecondsBeforeTimedOut")
    """The estimated number of seconds that remain before the job execution status will be changed to TIMED_OUT. The
    actual job execution timeout can occur up to 60 seconds later than the estimated duration."""

    version_number: Optional[int] = Field(default=UNSET, alias="versionNumber")
    """The version of the job execution. Job execution versions are incremented each time they are updated by a
    device."""

    execution_number: Optional[int] = Field(default=UNSET, alias="executionNumber")
    """A number that identifies a particular job execution on a particular device. It can be used later in commands that
    return or update job execution information."""

    job_document: Optional[str] = Field(default=UNSET, alias="jobDocument")
    """The content of the job document."""


class DataJobsIotJobExecutionDict(TypedDict):
    job_id: NotRequired[str]
    thing_name: NotRequired[str]
    status: NotRequired[StatusAwsIoTJobsApiOrStr]
    status_details: NotRequired[dict[str, str]]
    queued_at: NotRequired[int]
    started_at: NotRequired[int]
    last_updated_at: NotRequired[int]
    approximate_seconds_before_timed_out: NotRequired[int]
    version_number: NotRequired[int]
    execution_number: NotRequired[int]
    job_document: NotRequired[str]
