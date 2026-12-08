from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetPolicyResponse(SdkBaseModel):
    policy_name: Optional[str] = Field(default=UNSET, alias="policyName")
    """The policy name."""

    policy_arn: Optional[str] = Field(default=UNSET, alias="policyArn")
    """The policy ARN."""

    policy_document: Optional[str] = Field(default=UNSET, alias="policyDocument")
    """The JSON document that describes the policy."""

    default_version_id: Optional[str] = Field(default=UNSET, alias="defaultVersionId")
    """The default policy version ID."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date the policy was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date the policy was last modified."""

    generation_id: Optional[str] = Field(default=UNSET, alias="generationId")
    """The generation ID of the policy."""


class GetPolicyResponseDict(TypedDict):
    policy_name: NotRequired[str]
    policy_arn: NotRequired[str]
    policy_document: NotRequired[str]
    default_version_id: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    generation_id: NotRequired[str]
