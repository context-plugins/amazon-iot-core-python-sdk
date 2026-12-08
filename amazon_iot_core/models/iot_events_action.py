from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IotEventsAction(SdkBaseModel):
    input_name: str = Field(alias="inputName")
    """The name of the IoT Events input."""

    message_id: Optional[str] = Field(default=UNSET, alias="messageId")
    """The ID of the message. The default messageId is a new UUID value. When batchMode is true, you can't specify a
    messageId--a new UUID value will be assigned. Assign a value to this property to ensure that only one input
    (message) with a given messageId will be processed by an IoT Events detector."""

    batch_mode: Optional[bool] = Field(default=UNSET, alias="batchMode")
    """Whether to process the event actions as a batch. The default value is false. When batchMode is true, you can't
    specify a messageId. When batchMode is true and the rule SQL statement evaluates to an Array, each Array element is
    treated as a separate message when it's sent to IoT Events by calling BatchPutMessage . The resulting array can't
    have more than 10 messages."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the role that grants IoT permission to send an input to an IoT Events detector.
    ("Action":"iotevents:BatchPutMessage")."""


class IotEventsActionDict(TypedDict):
    input_name: str
    message_id: NotRequired[str]
    batch_mode: NotRequired[bool]
    role_arn: str
