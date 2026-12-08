from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .thing_group_properties import ThingGroupProperties, ThingGroupPropertiesDict


class ThingGroupsRequest(SdkBaseModel):
    parent_group_name: Optional[str] = Field(default=UNSET, alias="parentGroupName")
    """The name of the parent thing group."""

    thing_group_properties: Optional[ThingGroupProperties] = Field(default=UNSET, alias="thingGroupProperties")
    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the thing group."""


class ThingGroupsRequestDict(TypedDict):
    parent_group_name: NotRequired[str]
    thing_group_properties: NotRequired[ThingGroupPropertiesDict]
    tags: NotRequired[list[TagModelDict]]
