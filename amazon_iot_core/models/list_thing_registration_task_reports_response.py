from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.report_type import ReportTypeOrStr


class ListThingRegistrationTaskReportsResponse(SdkBaseModel):
    resource_links: Optional[list[str]] = Field(default=UNSET, alias="resourceLinks")
    """Links to the task resources."""

    report_type: Optional[ReportTypeOrStr] = Field(default=UNSET, alias="reportType")
    """The type of task report."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListThingRegistrationTaskReportsResponseDict(TypedDict):
    resource_links: NotRequired[list[str]]
    report_type: NotRequired[ReportTypeOrStr]
    next_token: NotRequired[str]
