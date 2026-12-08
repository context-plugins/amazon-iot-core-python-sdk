from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_job_execution import StatusJobExecutionOrStr
from .job_execution_status_details import JobExecutionStatusDetails, JobExecutionStatusDetailsDict


class JobExecution(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier you assigned to the job when it was created."""

    status: Optional[StatusJobExecutionOrStr] = UNSET
    """The status of the job execution (IN_PROGRESS, QUEUED, FAILED, SUCCEEDED, TIMED_OUT, CANCELED, or REJECTED)."""

    force_canceled: Optional[bool] = Field(default=UNSET, alias="forceCanceled")
    """Will be true if the job execution was canceled with the optional force parameter set to true."""

    status_details: Optional[JobExecutionStatusDetails] = Field(default=UNSET, alias="statusDetails")
    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of the thing on which the job execution is running."""

    queued_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="queuedAt")
    """The time, in seconds since the epoch, when the job execution was queued."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The time, in seconds since the epoch, when the job execution started."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time, in seconds since the epoch, when the job execution was last updated."""

    execution_number: Optional[int] = Field(default=UNSET, alias="executionNumber")
    """A string (consisting of the digits "0" through "9") which identifies this particular job execution on this
    particular device. It can be used in commands which return or update job execution information."""

    version_number: Optional[int] = Field(default=UNSET, alias="versionNumber")
    """The version of the job execution. Job execution versions are incremented each time they are updated by a
    device."""

    approximate_seconds_before_timed_out: Optional[int] = Field(default=UNSET, alias="approximateSecondsBeforeTimedOut")
    """The estimated number of seconds that remain before the job execution status will be changed to TIMED_OUT. The
    timeout interval can be anywhere between 1 minute and 7 days (1 to 10080 minutes). The actual job execution timeout
    can occur up to 60 seconds later than the estimated duration. This value will not be included if the job execution
    has reached a terminal status."""


class JobExecutionDict(TypedDict):
    job_id: NotRequired[str]
    status: NotRequired[StatusJobExecutionOrStr]
    force_canceled: NotRequired[bool]
    status_details: NotRequired[JobExecutionStatusDetailsDict]
    thing_arn: NotRequired[str]
    queued_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    execution_number: NotRequired[int]
    version_number: NotRequired[int]
    approximate_seconds_before_timed_out: NotRequired[int]
