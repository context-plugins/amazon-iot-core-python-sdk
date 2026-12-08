from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_things_jobs_request import StatusThingsJobsRequestOrStr


class ThingsJobsRequest(SdkBaseModel):
    status: StatusThingsJobsRequestOrStr
    """The new status for the job execution (IN_PROGRESS, FAILED, SUCCESS, or REJECTED). This must be specified on every
    update."""

    status_details: Optional[dict[str, str]] = Field(default=UNSET, alias="statusDetails")
    """Optional. A collection of name/value pairs that describe the status of the job execution. If not specified, the
    statusDetails are unchanged. The maximum length of the value in the name/value pair is 1,024 characters."""

    step_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="stepTimeoutInMinutes")
    """Specifies the amount of time this device has to finish execution of this job. If the job execution status is not
    set to a terminal state before this timer expires, or before the timer is reset (by again calling
    UpdateJobExecution, setting the status to IN_PROGRESS, and specifying a new timeout value in this field) the job
    execution status will be automatically set to TIMED_OUT. Note that setting or resetting the step timeout has no
    effect on the in progress timeout that may have been specified when the job was created (CreateJob using field
    timeoutConfig). Valid values for this parameter range"""

    expected_version: Optional[int] = Field(default=UNSET, alias="expectedVersion")
    """Optional. The expected current version of the job execution. Each time you update the job execution, its version
    is incremented. If the version of the job execution stored in Jobs does not match, the update is rejected with a
    VersionMismatch error, and an ErrorResponse that contains the current job execution status data is returned. (This
    makes it unnecessary to perform a separate DescribeJobExecution request in order to obtain the job execution status
    data.)"""

    include_job_execution_state: Optional[bool] = Field(default=UNSET, alias="includeJobExecutionState")
    """Optional. When included and set to true, the response contains the JobExecutionState data. The default is
    false."""

    include_job_document: Optional[bool] = Field(default=UNSET, alias="includeJobDocument")
    """Optional. When set to true, the response contains the job document. The default is false."""

    execution_number: Optional[int] = Field(default=UNSET, alias="executionNumber")
    """Optional. A number that identifies a particular job execution on a particular device."""


class ThingsJobsRequestDict(TypedDict):
    status: StatusThingsJobsRequestOrStr
    status_details: NotRequired[dict[str, str]]
    step_timeout_in_minutes: NotRequired[int]
    expected_version: NotRequired[int]
    include_job_execution_state: NotRequired[bool]
    include_job_document: NotRequired[bool]
    execution_number: NotRequired[int]
