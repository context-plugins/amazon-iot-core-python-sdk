from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RoleAliasDescription(SdkBaseModel):
    role_alias: Optional[str] = Field(default=UNSET, alias="roleAlias")
    """The role alias."""

    role_alias_arn: Optional[str] = Field(default=UNSET, alias="roleAliasArn")
    """The ARN of the role alias."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The role ARN."""

    owner: Optional[str] = UNSET
    """The role alias owner."""

    credential_duration_seconds: Optional[int] = Field(default=UNSET, alias="credentialDurationSeconds")
    """The number of seconds for which the credential is valid."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The UNIX timestamp of when the role alias was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The UNIX timestamp of when the role alias was last modified."""


class RoleAliasDescriptionDict(TypedDict):
    role_alias: NotRequired[str]
    role_alias_arn: NotRequired[str]
    role_arn: NotRequired[str]
    owner: NotRequired[str]
    credential_duration_seconds: NotRequired[int]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
