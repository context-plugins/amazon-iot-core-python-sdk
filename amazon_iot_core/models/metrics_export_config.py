from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MetricsExportConfig(SdkBaseModel):
    mqtt_topic: str = Field(alias="mqttTopic")
    """The MQTT topic that Device Defender Detect should publish messages to for metrics export."""

    role_arn: str = Field(alias="roleArn")
    """This role ARN has permission to publish MQTT messages, after which Device Defender Detect can assume the role and
    publish messages on your behalf."""


class MetricsExportConfigDict(TypedDict):
    mqtt_topic: str
    role_arn: str
