from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_device_metadata import LoRaWanDeviceMetadata, LoRaWanDeviceMetadataDict
from .sidewalk_device_metadata import SidewalkDeviceMetadata, SidewalkDeviceMetadataDict


class GetWirelessDeviceStatisticsResponse(SdkBaseModel):
    wireless_device_id: Optional[str] = Field(default=UNSET, alias="WirelessDeviceId")
    """The ID of the wireless device."""

    last_uplink_received_at: Optional[str] = Field(default=UNSET, alias="LastUplinkReceivedAt")
    """The date and time when the most recent uplink was received. This value is only valid for 3 months."""

    lo_ra_wan: Optional[LoRaWanDeviceMetadata] = Field(default=UNSET, alias="LoRaWAN")
    sidewalk: Optional[SidewalkDeviceMetadata] = Field(default=UNSET, alias="Sidewalk")


class GetWirelessDeviceStatisticsResponseDict(TypedDict):
    wireless_device_id: NotRequired[str]
    last_uplink_received_at: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanDeviceMetadataDict]
    sidewalk: NotRequired[SidewalkDeviceMetadataDict]
