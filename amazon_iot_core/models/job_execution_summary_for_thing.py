from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_execution_summary import JobExecutionSummary, JobExecutionSummaryDict


class JobExecutionSummaryForThing(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")
    """The unique identifier you assigned to this job when it was created."""

    job_execution_summary: Optional[JobExecutionSummary] = Field(default=UNSET, alias="jobExecutionSummary")


class JobExecutionSummaryForThingDict(TypedDict):
    job_id: NotRequired[str]
    job_execution_summary: NotRequired[JobExecutionSummaryDict]
