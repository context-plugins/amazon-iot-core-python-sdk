from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoleAliasesRequestUpdateRoleAlias(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The role ARN."""

    credential_duration_seconds: Optional[int] = Field(default=UNSET, alias="credentialDurationSeconds")
    """The number of seconds the credential will be valid. This value must be less than or equal to the maximum session
    duration of the IAM role that the role alias references."""


class RoleAliasesRequestUpdateRoleAliasDict(TypedDict):
    role_arn: NotRequired[str]
    credential_duration_seconds: NotRequired[int]
