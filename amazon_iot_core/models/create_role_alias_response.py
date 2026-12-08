from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateRoleAliasResponse(SdkBaseModel):
    role_alias: Optional[str] = Field(default=UNSET, alias="roleAlias")
    """The role alias."""

    role_alias_arn: Optional[str] = Field(default=UNSET, alias="roleAliasArn")
    """The role alias ARN."""


class CreateRoleAliasResponseDict(TypedDict):
    role_alias: NotRequired[str]
    role_alias_arn: NotRequired[str]
