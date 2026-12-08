from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.fuota_device_status import FuotaDeviceStatusOrStr
from .enums.positioning_wireless_device_statistics import PositioningWirelessDeviceStatisticsOrStr
from .enums.type_sidewalk import TypeSidewalkOrStr
from .lo_ra_wan_list_device import LoRaWanListDevice, LoRaWanListDeviceDict
from .sidewalk_list_device import SidewalkListDevice, SidewalkListDeviceDict


class WirelessDeviceStatistics(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the wireless device reporting the data."""

    type_: Optional[TypeSidewalkOrStr] = Field(default=UNSET, alias="Type")
    """The wireless device type."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    destination_name: Optional[str] = Field(default=UNSET, alias="DestinationName")
    """The name of the destination to which the device is assigned."""

    last_uplink_received_at: Optional[str] = Field(default=UNSET, alias="LastUplinkReceivedAt")
    """The date and time when the most recent uplink was received. Theis value is only valid for 3 months."""

    lo_ra_wan: Optional[LoRaWanListDevice] = Field(default=UNSET, alias="LoRaWAN")
    sidewalk: Optional[SidewalkListDevice] = Field(default=UNSET, alias="Sidewalk")
    fuota_device_status: Optional[FuotaDeviceStatusOrStr] = Field(default=UNSET, alias="FuotaDeviceStatus")
    multicast_device_status: Optional[str] = Field(default=UNSET, alias="MulticastDeviceStatus")
    """The status of the wireless device in the multicast group."""

    mc_group_id: Optional[int] = Field(default=UNSET, alias="McGroupId")
    positioning: Optional[PositioningWirelessDeviceStatisticsOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for LoRaWAN and Amazon Sidewalk enabled devices."""


class WirelessDeviceStatisticsDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    type_: NotRequired[TypeSidewalkOrStr]
    name: NotRequired[str]
    destination_name: NotRequired[str]
    last_uplink_received_at: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanListDeviceDict]
    sidewalk: NotRequired[SidewalkListDeviceDict]
    fuota_device_status: NotRequired[FuotaDeviceStatusOrStr]
    multicast_device_status: NotRequired[str]
    mc_group_id: NotRequired[int]
    positioning: NotRequired[PositioningWirelessDeviceStatisticsOrStr]
