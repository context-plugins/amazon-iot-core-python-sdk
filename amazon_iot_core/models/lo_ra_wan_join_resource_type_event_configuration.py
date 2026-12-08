from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wireless_device_event_topic import WirelessDeviceEventTopicOrStr


class LoRaWanJoinResourceTypeEventConfiguration(SdkBaseModel):
    wireless_device_event_topic: Optional[WirelessDeviceEventTopicOrStr] = Field(
        default=UNSET, alias="WirelessDeviceEventTopic"
    )
    """Denotes whether the wireless device join event topic is enabled or disabled."""


class LoRaWanJoinResourceTypeEventConfigurationDict(TypedDict):
    wireless_device_event_topic: NotRequired[WirelessDeviceEventTopicOrStr]
