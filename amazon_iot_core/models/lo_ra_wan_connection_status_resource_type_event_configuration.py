from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wireless_gateway_event_topic import WirelessGatewayEventTopicOrStr


class LoRaWanConnectionStatusResourceTypeEventConfiguration(SdkBaseModel):
    wireless_gateway_event_topic: Optional[WirelessGatewayEventTopicOrStr] = Field(
        default=UNSET, alias="WirelessGatewayEventTopic"
    )
    """Denotes whether the wireless gateway connection status event topic is enabled or disabled."""


class LoRaWanConnectionStatusResourceTypeEventConfigurationDict(TypedDict):
    wireless_gateway_event_topic: NotRequired[WirelessGatewayEventTopicOrStr]
