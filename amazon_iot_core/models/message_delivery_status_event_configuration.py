from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.wireless_device_id_event_topic_message_delivery_status_event_configuration import (
    WirelessDeviceIdEventTopicMessageDeliveryStatusEventConfigurationOrStr,
)
from .sidewalk_event_notification_configurations import (
    SidewalkEventNotificationConfigurations,
    SidewalkEventNotificationConfigurationsDict,
)


class MessageDeliveryStatusEventConfiguration(SdkBaseModel):
    sidewalk: Optional[SidewalkEventNotificationConfigurations] = Field(default=UNSET, alias="Sidewalk")
    wireless_device_id_event_topic: Optional[
        WirelessDeviceIdEventTopicMessageDeliveryStatusEventConfigurationOrStr
    ] = Field(default=UNSET, alias="WirelessDeviceIdEventTopic")
    """Denotes whether the wireless device ID message delivery status event topic is enabled or disabled."""


class MessageDeliveryStatusEventConfigurationDict(TypedDict):
    sidewalk: NotRequired[SidewalkEventNotificationConfigurationsDict]
    wireless_device_id_event_topic: NotRequired[WirelessDeviceIdEventTopicMessageDeliveryStatusEventConfigurationOrStr]
