from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wireless_device_id_event_topic_join_event_configuration import (
    WirelessDeviceIdEventTopicJoinEventConfigurationOrStr,
)
from .lo_ra_wan_join_event_notification_configurations import (
    LoRaWanJoinEventNotificationConfigurations,
    LoRaWanJoinEventNotificationConfigurationsDict,
)


class JoinEventConfiguration(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanJoinEventNotificationConfigurations] = Field(default=UNSET, alias="LoRaWAN")
    wireless_device_id_event_topic: Optional[WirelessDeviceIdEventTopicJoinEventConfigurationOrStr] = Field(
        default=UNSET, alias="WirelessDeviceIdEventTopic"
    )
    """Denotes whether the wireless device ID join event topic is enabled or disabled."""


class JoinEventConfigurationDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanJoinEventNotificationConfigurationsDict]
    wireless_device_id_event_topic: NotRequired[WirelessDeviceIdEventTopicJoinEventConfigurationOrStr]
