from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wireless_gateway_id_event_topic import WirelessGatewayIdEventTopicOrStr
from .lo_ra_wan_connection_status_event_notification_configurations import (
    LoRaWanConnectionStatusEventNotificationConfigurations,
    LoRaWanConnectionStatusEventNotificationConfigurationsDict,
)


class ConnectionStatusEventConfiguration(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanConnectionStatusEventNotificationConfigurations] = Field(default=UNSET, alias="LoRaWAN")
    wireless_gateway_id_event_topic: Optional[WirelessGatewayIdEventTopicOrStr] = Field(
        default=UNSET, alias="WirelessGatewayIdEventTopic"
    )
    """Denotes whether the wireless gateway ID connection status event topic is enabled or disabled."""


class ConnectionStatusEventConfigurationDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanConnectionStatusEventNotificationConfigurationsDict]
    wireless_gateway_id_event_topic: NotRequired[WirelessGatewayIdEventTopicOrStr]
