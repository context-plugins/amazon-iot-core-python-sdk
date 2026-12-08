from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AlertTarget(SdkBaseModel):
    alert_target_arn: str = Field(alias="alertTargetArn")
    """The Amazon Resource Name (ARN) of the notification target to which alerts are sent."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the role that grants permission to send alerts to the notification target."""


class AlertTargetDict(TypedDict):
    alert_target_arn: str
    role_arn: str
