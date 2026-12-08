from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .kafka_action_header import KafkaActionHeader, KafkaActionHeaderDict


class KafkaAction(SdkBaseModel):
    destination_arn: str = Field(alias="destinationArn")
    """The ARN of Kafka action's VPC TopicRuleDestination."""

    topic: str
    """The Kafka topic for messages to be sent to the Kafka broker."""

    key: Optional[str] = UNSET
    """The Kafka message key."""

    partition: Optional[str] = UNSET
    """The Kafka message partition."""

    client_properties: dict[str, str] = Field(alias="clientProperties")
    """Properties of the Apache Kafka producer client."""

    headers: Optional[list[KafkaActionHeader]] = UNSET
    """The list of Kafka headers that you specify."""


class KafkaActionDict(TypedDict):
    destination_arn: str
    topic: str
    key: NotRequired[str]
    partition: NotRequired[str]
    client_properties: dict[str, str]
    headers: NotRequired[list[KafkaActionHeaderDict]]
