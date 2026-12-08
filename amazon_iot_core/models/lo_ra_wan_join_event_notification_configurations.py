from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dev_eui_event_topic import DevEuiEventTopicOrStr


class LoRaWanJoinEventNotificationConfigurations(SdkBaseModel):
    dev_eui_event_topic: Optional[DevEuiEventTopicOrStr] = Field(default=UNSET, alias="DevEuiEventTopic")
    """Denotes whether the Dev EUI join event topic is enabled or disabled."""


class LoRaWanJoinEventNotificationConfigurationsDict(TypedDict):
    dev_eui_event_topic: NotRequired[DevEuiEventTopicOrStr]
