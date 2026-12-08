from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreatePolicyResponse(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The policy name."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    """The policy ARN."""

    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    """The JSON document that describes the policy."""

    policy_version_id: Optional[str] = Field(default=UNSET, alias="policyVersionId")
    """The policy version ID."""


class CreatePolicyResponseDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
    policy_document: NotRequired[str]
    policy_version_id: NotRequired[str]
