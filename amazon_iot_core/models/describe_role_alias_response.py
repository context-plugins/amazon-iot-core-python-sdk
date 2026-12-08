from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role_alias_description import RoleAliasDescription, RoleAliasDescriptionDict


class DescribeRoleAliasResponse(SdkBaseModel):
    role_alias_description: Optional[RoleAliasDescription] = Field(default=UNSET, alias="roleAliasDescription")


class DescribeRoleAliasResponseDict(TypedDict):
    role_alias_description: NotRequired[RoleAliasDescriptionDict]
