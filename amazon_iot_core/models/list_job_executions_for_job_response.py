from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_execution_summary_for_job import JobExecutionSummaryForJob, JobExecutionSummaryForJobDict


class ListJobExecutionsForJobResponse(SdkBaseModel):
    execution_summaries: Optional[list[JobExecutionSummaryForJob]] = Field(default=UNSET, alias="executionSummaries")
    """A list of job execution summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListJobExecutionsForJobResponseDict(TypedDict):
    execution_summaries: NotRequired[list[JobExecutionSummaryForJobDict]]
    next_token: NotRequired[str]
