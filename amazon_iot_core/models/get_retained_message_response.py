from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetRetainedMessageResponse(SdkBaseModel):
    topic: Optional[str] = UNSET
    """The topic name to which the retained message was published."""

    payload: Optional[str] = UNSET
    """The Base64-encoded message payload of the retained message body."""

    qos: Optional[int] = UNSET
    """The quality of service (QoS) level used to publish the retained message."""

    last_modified_time: Optional[int] = Field(default=UNSET, alias="lastModifiedTime")
    """The Epoch date and time, in milliseconds, when the retained message was stored by IoT."""

    user_properties: Optional[str] = Field(default=UNSET, alias="userProperties")
    """A base64-encoded JSON string that includes an array of JSON objects, or null if the retained message doesn't
    include any user properties. The following example userProperties parameter is a JSON string that represents two
    user properties. Note that it will be base64-encoded: [{"deviceName": "alpha"}, {"deviceCnt": "45"}]"""


class GetRetainedMessageResponseDict(TypedDict):
    topic: NotRequired[str]
    payload: NotRequired[str]
    qos: NotRequired[int]
    last_modified_time: NotRequired[int]
    user_properties: NotRequired[str]
