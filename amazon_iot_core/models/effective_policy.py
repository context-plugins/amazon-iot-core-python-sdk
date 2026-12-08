from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EffectivePolicy(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The policy name."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    """The policy ARN."""

    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    """The IAM policy document."""


class EffectivePolicyDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
    policy_document: NotRequired[str]
