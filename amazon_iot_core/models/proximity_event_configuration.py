from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wireless_device_id_event_topic_proximity_event_configuration import (
    WirelessDeviceIdEventTopicProximityEventConfigurationOrStr,
)
from .sidewalk_event_notification_configurations import (
    SidewalkEventNotificationConfigurations,
    SidewalkEventNotificationConfigurationsDict,
)


class ProximityEventConfiguration(SdkBaseModel):
    sidewalk: Optional[SidewalkEventNotificationConfigurations] = Field(default=UNSET, alias="Sidewalk")
    wireless_device_id_event_topic: Optional[WirelessDeviceIdEventTopicProximityEventConfigurationOrStr] = Field(
        default=UNSET, alias="WirelessDeviceIdEventTopic"
    )
    """Denotes whether the wireless device ID proximity event topic is enabled or disabled."""


class ProximityEventConfigurationDict(TypedDict):
    sidewalk: NotRequired[SidewalkEventNotificationConfigurationsDict]
    wireless_device_id_event_topic: NotRequired[WirelessDeviceIdEventTopicProximityEventConfigurationOrStr]
