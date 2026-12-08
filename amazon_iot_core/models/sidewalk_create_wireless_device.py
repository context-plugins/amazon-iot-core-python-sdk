from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_positioning import SidewalkPositioning, SidewalkPositioningDict


class SidewalkCreateWirelessDevice(SdkBaseModel):
    device_profile_id: Optional[str] = Field(default=UNSET, alias="DeviceProfileId")
    """The ID of the Sidewalk device profile."""

    positioning: Optional[SidewalkPositioning] = Field(default=UNSET, alias="Positioning")
    sidewalk_manufacturing_sn: Optional[str] = Field(default=UNSET, alias="SidewalkManufacturingSn")
    """The Sidewalk manufacturing serial number."""


class SidewalkCreateWirelessDeviceDict(TypedDict):
    device_profile_id: NotRequired[str]
    positioning: NotRequired[SidewalkPositioningDict]
    sidewalk_manufacturing_sn: NotRequired[str]
