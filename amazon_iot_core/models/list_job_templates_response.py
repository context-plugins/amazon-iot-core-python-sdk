from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .job_template_summary import JobTemplateSummary, JobTemplateSummaryDict


class ListJobTemplatesResponse(SdkBaseModel):
    job_templates: Optional[list[JobTemplateSummary]] = Field(default=UNSET, alias="jobTemplates")
    """A list of objects that contain information about the job templates."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListJobTemplatesResponseDict(TypedDict):
    job_templates: NotRequired[list[JobTemplateSummaryDict]]
    next_token: NotRequired[str]
