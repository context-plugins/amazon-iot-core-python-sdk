from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_execution_summary import JobExecutionSummary, JobExecutionSummaryDict


class JobExecutionSummaryForJob(SdkBaseModel):
    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of the thing on which the job execution is running."""

    job_execution_summary: Optional[JobExecutionSummary] = Field(default=UNSET, alias="jobExecutionSummary")


class JobExecutionSummaryForJobDict(TypedDict):
    thing_arn: NotRequired[str]
    job_execution_summary: NotRequired[JobExecutionSummaryDict]
