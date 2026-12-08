from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_send_data_to_device import LoRaWanSendDataToDevice, LoRaWanSendDataToDeviceDict
from .sidewalk_send_data_to_device import SidewalkSendDataToDevice, SidewalkSendDataToDeviceDict


class WirelessMetadata(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanSendDataToDevice] = Field(default=UNSET, alias="LoRaWAN")
    sidewalk: Optional[SidewalkSendDataToDevice] = Field(default=UNSET, alias="Sidewalk")


class WirelessMetadataDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanSendDataToDeviceDict]
    sidewalk: NotRequired[SidewalkSendDataToDeviceDict]
