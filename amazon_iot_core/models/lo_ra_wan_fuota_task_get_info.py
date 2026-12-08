from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LoRaWanFuotaTaskGetInfo(SdkBaseModel):
    rf_region: Optional[str] = Field(default=UNSET, alias="RfRegion")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")


class LoRaWanFuotaTaskGetInfoDict(TypedDict):
    rf_region: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
