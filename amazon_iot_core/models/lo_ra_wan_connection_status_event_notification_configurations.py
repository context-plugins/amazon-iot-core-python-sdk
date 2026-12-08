from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.gateway_eui_event_topic import GatewayEuiEventTopicOrStr


class LoRaWanConnectionStatusEventNotificationConfigurations(SdkBaseModel):
    gateway_eui_event_topic: Optional[GatewayEuiEventTopicOrStr] = Field(default=UNSET, alias="GatewayEuiEventTopic")
    """Denotes whether the gateway EUI connection status event topic is enabled or disabled."""


class LoRaWanConnectionStatusEventNotificationConfigurationsDict(TypedDict):
    gateway_eui_event_topic: NotRequired[GatewayEuiEventTopicOrStr]
