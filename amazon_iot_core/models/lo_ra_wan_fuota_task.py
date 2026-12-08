from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rf_region import RfRegionOrStr


class LoRaWanFuotaTask(SdkBaseModel):
    rf_region: Optional[RfRegionOrStr] = Field(default=UNSET, alias="RfRegion")


class LoRaWanFuotaTaskDict(TypedDict):
    rf_region: NotRequired[RfRegionOrStr]
