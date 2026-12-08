from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingGroupsUpdateThingGroupsForThingRequest(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The thing whose group memberships will be updated."""

    thing_groups_to_add: Optional[list[str]] = Field(default=UNSET, alias="thingGroupsToAdd")
    """The groups to which the thing will be added."""

    thing_groups_to_remove: Optional[list[str]] = Field(default=UNSET, alias="thingGroupsToRemove")
    """The groups from which the thing will be removed."""

    override_dynamic_groups: Optional[bool] = Field(default=UNSET, alias="overrideDynamicGroups")
    """Override dynamic thing groups with static thing groups when 10-group limit is reached. If a thing belongs to 10
    thing groups, and one or more of those groups are dynamic thing groups, adding a thing to a static group removes the
    thing from the last dynamic group."""


class ThingGroupsUpdateThingGroupsForThingRequestDict(TypedDict):
    thing_name: NotRequired[str]
    thing_groups_to_add: NotRequired[list[str]]
    thing_groups_to_remove: NotRequired[list[str]]
    override_dynamic_groups: NotRequired[bool]
