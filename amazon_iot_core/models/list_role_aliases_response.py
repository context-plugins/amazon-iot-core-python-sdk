from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRoleAliasesResponse(SdkBaseModel):
    role_aliases: Optional[list[str]] = Field(default=UNSET, alias="roleAliases")
    """The role aliases."""

    next_marker: Optional[str] = Field(default=UNSET, alias="nextMarker")
    """A marker used to get the next set of results."""


class ListRoleAliasesResponseDict(TypedDict):
    role_aliases: NotRequired[list[str]]
    next_marker: NotRequired[str]
