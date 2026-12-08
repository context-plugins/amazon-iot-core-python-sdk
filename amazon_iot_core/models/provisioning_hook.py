from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProvisioningHook(SdkBaseModel):
    payload_version: Optional[str] = Field(default=UNSET, alias="payloadVersion")
    """The payload that was sent to the target function. Note: Only Lambda functions are currently supported."""

    target_arn: str = Field(alias="targetArn")
    """The ARN of the target function. Note: Only Lambda functions are currently supported."""


class ProvisioningHookDict(TypedDict):
    payload_version: NotRequired[str]
    target_arn: str
