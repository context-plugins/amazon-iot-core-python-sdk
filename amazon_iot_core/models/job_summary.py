from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_job_summary import StatusJobSummaryOrStr
from .enums.target_selection_variant_zqvbmz import TargetSelectionVariantZqvbmzOrStr


class JobSummary(SdkBaseModel):
    job_arn: Optional[str] = Field(default=UNSET, alias="jobArn")
    """The job ARN."""

    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier you assigned to this job when it was created."""

    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")
    """The ID of the thing group."""

    target_selection: Optional[TargetSelectionVariantZqvbmzOrStr] = Field(default=UNSET, alias="targetSelection")
    """Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all those things specified
    as targets have completed the job (SNAPSHOT). If continuous, the job may also be run on a thing when a change is
    detected in a target. For example, a job will run on a thing when the thing is added to a target group, even after
    the job was completed by all things originally in the group. We recommend that you use continuous jobs instead of
    snapshot jobs for dynamic thing group targets. By using continuous jobs, devices that join the group receive the job
    execution even after the jo"""

    status: Optional[StatusJobSummaryOrStr] = UNSET
    """The job summary status."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time, in seconds since the epoch, when the job was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The time, in seconds since the epoch, when the job was last updated."""

    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    """The time, in seconds since the epoch, when the job completed."""

    is_concurrent: Optional[bool] = Field(default=UNSET, alias="isConcurrent")
    """Indicates whether a job is concurrent. Will be true when a job is rolling out new job executions or canceling
    previously created executions, otherwise false."""


class JobSummaryDict(TypedDict):
    job_arn: NotRequired[str]
    job_id: NotRequired[str]
    thing_group_id: NotRequired[str]
    target_selection: NotRequired[TargetSelectionVariantZqvbmzOrStr]
    status: NotRequired[StatusJobSummaryOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
    is_concurrent: NotRequired[bool]
