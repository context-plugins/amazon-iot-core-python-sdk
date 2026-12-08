from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.amazon_id_event_topic import AmazonIdEventTopicOrStr


class SidewalkEventNotificationConfigurations(SdkBaseModel):
    amazon_id_event_topic: Optional[AmazonIdEventTopicOrStr] = Field(default=UNSET, alias="AmazonIdEventTopic")
    """Denotes whether the Amazon ID event topic is enabled or disabled."""


class SidewalkEventNotificationConfigurationsDict(TypedDict):
    amazon_id_event_topic: NotRequired[AmazonIdEventTopicOrStr]
