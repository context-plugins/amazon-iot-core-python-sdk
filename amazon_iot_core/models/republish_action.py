from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mqtt_headers import MqttHeaders, MqttHeadersDict


class RepublishAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants access."""

    topic: str
    """The name of the MQTT topic."""

    qos: Optional[int] = UNSET
    """The Quality of Service (QoS) level to use when republishing messages. The default value is 0."""

    headers: Optional[MqttHeaders] = UNSET


class RepublishActionDict(TypedDict):
    role_arn: str
    topic: str
    qos: NotRequired[int]
    headers: NotRequired[MqttHeadersDict]
