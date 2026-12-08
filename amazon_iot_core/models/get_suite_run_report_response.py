from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetSuiteRunReportResponse(SdkBaseModel):
    qualification_report_download_url: Optional[str] = Field(default=UNSET, alias="qualificationReportDownloadUrl")
    """Download URL of the qualification report."""


class GetSuiteRunReportResponseDict(TypedDict):
    qualification_report_download_url: NotRequired[str]
