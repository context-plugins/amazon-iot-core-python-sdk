from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_version_summary import PackageVersionSummary, PackageVersionSummaryDict


class ListPackageVersionsResponse(SdkBaseModel):
    package_version_summaries: Optional[list[PackageVersionSummary]] = Field(
        default=UNSET, alias="packageVersionSummaries"
    )
    """Lists the package versions associated to the package."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""


class ListPackageVersionsResponseDict(TypedDict):
    package_version_summaries: NotRequired[list[PackageVersionSummaryDict]]
    next_token: NotRequired[str]
