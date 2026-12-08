from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_job_template_summary import ManagedJobTemplateSummary, ManagedJobTemplateSummaryDict


class ListManagedJobTemplatesResponse(SdkBaseModel):
    managed_job_templates: Optional[list[ManagedJobTemplateSummary]] = Field(default=UNSET, alias="managedJobTemplates")
    """A list of managed job templates that are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to retrieve the next set of results."""


class ListManagedJobTemplatesResponseDict(TypedDict):
    managed_job_templates: NotRequired[list[ManagedJobTemplateSummaryDict]]
    next_token: NotRequired[str]
