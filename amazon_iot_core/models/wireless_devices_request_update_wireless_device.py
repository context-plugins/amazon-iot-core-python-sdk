from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.positioning_enabled import PositioningEnabledOrStr
from .lo_ra_wan_update_device import LoRaWanUpdateDevice, LoRaWanUpdateDeviceDict
from .sidewalk_update_wireless_device import SidewalkUpdateWirelessDevice, SidewalkUpdateWirelessDeviceDict


class WirelessDevicesRequestUpdateWirelessDevice(SdkBaseModel):
    destination_name: Optional[str] = Field(default=UNSET, alias="DestinationName")
    """The name of the new destination for the device."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The new name of the resource. The following special characters aren't accepted: &lt;&gt;^#~$"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description of the resource."""

    lo_ra_wan: Optional[LoRaWanUpdateDevice] = Field(default=UNSET, alias="LoRaWAN")
    positioning: Optional[PositioningEnabledOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for LoRaWAN and Sidewalk devices."""

    sidewalk: Optional[SidewalkUpdateWirelessDevice] = Field(default=UNSET, alias="Sidewalk")


class WirelessDevicesRequestUpdateWirelessDeviceDict(TypedDict):
    destination_name: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanUpdateDeviceDict]
    positioning: NotRequired[PositioningEnabledOrStr]
    sidewalk: NotRequired[SidewalkUpdateWirelessDeviceDict]
