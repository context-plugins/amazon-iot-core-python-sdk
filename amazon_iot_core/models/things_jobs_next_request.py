from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingsJobsNextRequest(SdkBaseModel):
    status_details: Optional[dict[str, str]] = Field(default=UNSET, alias="statusDetails")
    """A collection of name/value pairs that describe the status of the job execution. If not specified, the
    statusDetails are unchanged. The maximum length of the value in the name/value pair is 1,024 characters."""

    step_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="stepTimeoutInMinutes")
    """Specifies the amount of time this device has to finish execution of this job. If the job execution status is not
    set to a terminal state before this timer expires, or before the timer is reset (by calling UpdateJobExecution,
    setting the status to IN_PROGRESS, and specifying a new timeout value in field stepTimeoutInMinutes) the job
    execution status will be automatically set to TIMED_OUT. Note that setting the step timeout has no effect on the in
    progress timeout that may have been specified when the job was created (CreateJob using field timeoutConfig). Valid
    values for this parameter range fr"""


class ThingsJobsNextRequestDict(TypedDict):
    status_details: NotRequired[dict[str, str]]
    step_timeout_in_minutes: NotRequired[int]
