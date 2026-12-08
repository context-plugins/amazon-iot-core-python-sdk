from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuditNotificationTarget(SdkBaseModel):
    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The ARN of the target (SNS topic) to which audit notifications are sent."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the role that grants permission to send notifications to the target."""

    enabled: Optional[bool] = UNSET
    """True if notifications to the target are enabled."""


class AuditNotificationTargetDict(TypedDict):
    target_arn: NotRequired[str]
    role_arn: NotRequired[str]
    enabled: NotRequired[bool]
