from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_job_execution_summary import StatusJobExecutionSummaryOrStr


class JobExecutionSummary(SdkBaseModel):
    status: Optional[StatusJobExecutionSummaryOrStr] = UNSET
    """The status of the job execution."""

    queued_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="queuedAt")
    """The time, in seconds since the epoch, when the job execution was queued."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The time, in seconds since the epoch, when the job execution started."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time, in seconds since the epoch, when the job execution was last updated."""

    execution_number: Optional[int] = Field(default=UNSET, alias="executionNumber")
    """A string (consisting of the digits "0" through "9") which identifies this particular job execution on this
    particular device. It can be used later in commands which return or update job execution information."""

    retry_attempt: Optional[int] = Field(default=UNSET, alias="retryAttempt")
    """The number that indicates how many retry attempts have been completed for this job on this device."""


class JobExecutionSummaryDict(TypedDict):
    status: NotRequired[StatusJobExecutionSummaryOrStr]
    queued_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    execution_number: NotRequired[int]
    retry_attempt: NotRequired[int]
