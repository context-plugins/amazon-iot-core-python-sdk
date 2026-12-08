from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KafkaActionHeader(SdkBaseModel):
    key: str
    """The key of the Kafka header."""

    value: str
    """The value of the Kafka header."""


class KafkaActionHeaderDict(TypedDict):
    key: str
    value: str
