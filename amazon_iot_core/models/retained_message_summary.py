from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetainedMessageSummary(SdkBaseModel):
    topic: Optional[str] = UNSET
    """The topic name to which the retained message was published."""

    payload_size: Optional[int] = Field(default=UNSET, alias="payloadSize")
    """The size of the retained message's payload in bytes."""

    qos: Optional[int] = UNSET
    """The quality of service (QoS) level used to publish the retained message."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="lastModifiedTime")
    """The Epoch date and time, in milliseconds, when the retained message was stored by IoT."""


class RetainedMessageSummaryDict(TypedDict):
    topic: NotRequired[str]
    payload_size: NotRequired[int]
    qos: NotRequired[int]
    last_modified_time: NotRequired[int]
