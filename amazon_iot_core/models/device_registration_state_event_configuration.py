from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wireless_device_id_event_topic import WirelessDeviceIdEventTopicOrStr
from .sidewalk_event_notification_configurations import (
    SidewalkEventNotificationConfigurations,
    SidewalkEventNotificationConfigurationsDict,
)


class DeviceRegistrationStateEventConfiguration(SdkBaseModel):
    sidewalk: Optional[SidewalkEventNotificationConfigurations] = Field(default=UNSET, alias="Sidewalk")
    wireless_device_id_event_topic: Optional[WirelessDeviceIdEventTopicOrStr] = Field(
        default=UNSET, alias="WirelessDeviceIdEventTopic"
    )
    """Denotes whether the wireless device ID device registration state event topic is enabled or disabled."""


class DeviceRegistrationStateEventConfigurationDict(TypedDict):
    sidewalk: NotRequired[SidewalkEventNotificationConfigurationsDict]
    wireless_device_id_event_topic: NotRequired[WirelessDeviceIdEventTopicOrStr]
