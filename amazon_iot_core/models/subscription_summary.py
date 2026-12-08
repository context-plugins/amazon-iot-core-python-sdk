from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubscriptionSummary(SdkBaseModel):
    topic_filter: str = Field(alias="topicFilter")
    """The topic filter pattern that the client is subscribed to. May include MQTT wildcards such as + (single-level)
    and # (multi-level)."""

    qos: int
    """The Quality of Service (QoS) level for the subscription. Valid values are 0 (at most once) and 1 (at least
    once)."""


class SubscriptionSummaryDict(TypedDict):
    topic_filter: str
    qos: int
