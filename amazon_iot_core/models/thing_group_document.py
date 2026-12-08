from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingGroupDocument(SdkBaseModel):
    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    """The thing group name."""

    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")
    """The thing group ID."""

    thing_group_description: Optional[str] = Field(default=UNSET, alias="thingGroupDescription")
    """The thing group description."""

    attributes: Optional[dict[str, str]] = UNSET
    """The thing group attributes."""

    parent_group_names: Optional[list[str]] = Field(default=UNSET, alias="parentGroupNames")
    """Parent group names."""


class ThingGroupDocumentDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_id: NotRequired[str]
    thing_group_description: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
    parent_group_names: NotRequired[list[str]]
