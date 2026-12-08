from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ota_update_summary import OtaUpdateSummary, OtaUpdateSummaryDict


class ListOtaUpdatesResponse(SdkBaseModel):
    ota_updates: Optional[list[OtaUpdateSummary]] = Field(default=UNSET, alias="otaUpdates")
    """A list of OTA update jobs."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to use to get the next set of results."""


class ListOtaUpdatesResponseDict(TypedDict):
    ota_updates: NotRequired[list[OtaUpdateSummaryDict]]
    next_token: NotRequired[str]
