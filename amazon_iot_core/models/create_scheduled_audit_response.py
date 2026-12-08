from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateScheduledAuditResponse(SdkBaseModel):
    scheduled_audit_arn: Optional[str] = Field(default=UNSET, alias="scheduledAuditArn")
    """The ARN of the scheduled audit."""


class CreateScheduledAuditResponseDict(TypedDict):
    scheduled_audit_arn: NotRequired[str]
