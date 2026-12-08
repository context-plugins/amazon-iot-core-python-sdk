from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_summary import PackageSummary, PackageSummaryDict


class ListPackagesResponse(SdkBaseModel):
    package_summaries: Optional[list[PackageSummary]] = Field(default=UNSET, alias="packageSummaries")
    """The software package summary."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""


class ListPackagesResponseDict(TypedDict):
    package_summaries: NotRequired[list[PackageSummaryDict]]
    next_token: NotRequired[str]
