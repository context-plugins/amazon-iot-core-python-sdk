from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_summary import JobSummary, JobSummaryDict


class ListJobsResponse(SdkBaseModel):
    jobs: Optional[list[JobSummary]] = UNSET
    """A list of jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListJobsResponseDict(TypedDict):
    jobs: NotRequired[list[JobSummaryDict]]
    next_token: NotRequired[str]
