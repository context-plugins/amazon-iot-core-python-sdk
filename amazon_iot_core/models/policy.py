from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Policy(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The policy name."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    """The policy ARN."""


class PolicyDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
