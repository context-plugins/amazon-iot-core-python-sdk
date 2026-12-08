from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_property import UserProperty, UserPropertyDict


class MqttHeaders(SdkBaseModel):
    payload_format_indicator: Optional[str] = Field(default=UNSET, alias="payloadFormatIndicator")
    """An Enum string value that indicates whether the payload is formatted as UTF-8. Valid values are UNSPECIFIED_BYTES
    and UTF8_DATA. For more information, see Payload Format Indicator from the MQTT Version 5.0 specification. Supports
    substitution templates."""

    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    """A UTF-8 encoded string that describes the content of the publishing message. For more information, see Content
    Type from the MQTT Version 5.0 specification. Supports substitution templates."""

    response_topic: Optional[str] = Field(default=UNSET, alias="responseTopic")
    """A UTF-8 encoded string that's used as the topic name for a response message. The response topic is used to
    describe the topic which the receiver should publish to as part of the request-response flow. The topic must not
    contain wildcard characters. For more information, see Response Topic from the MQTT Version 5.0 specification.
    Supports substitution templates."""

    correlation_data: Optional[str] = Field(default=UNSET, alias="correlationData")
    """The base64-encoded binary data used by the sender of the request message to identify which request the response
    message is for when it's received. For more information, see Correlation Data from the MQTT Version 5.0
    specification. This binary data must be based64-encoded. Supports substitution templates."""

    message_expiry: Optional[str] = Field(default=UNSET, alias="messageExpiry")
    """A user-defined integer value that will persist a message at the message broker for a specified amount of time to
    ensure that the message will expire if it's no longer relevant to the subscriber. The value of messageExpiry
    represents the number of seconds before it expires. For more information about the limits of messageExpiry, see
    Amazon Web Services IoT Core message broker and protocol limits and quotas from the Amazon Web Services Reference
    Guide. Supports substitution templates."""

    user_properties: Optional[list[UserProperty]] = Field(default=UNSET, alias="userProperties")
    """An array of key-value pairs that you define in the MQTT5 header."""


class MqttHeadersDict(TypedDict):
    payload_format_indicator: NotRequired[str]
    content_type: NotRequired[str]
    response_topic: NotRequired[str]
    correlation_data: NotRequired[str]
    message_expiry: NotRequired[str]
    user_properties: NotRequired[list[UserPropertyDict]]
