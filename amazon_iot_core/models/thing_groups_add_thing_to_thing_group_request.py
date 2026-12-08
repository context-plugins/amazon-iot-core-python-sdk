from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingGroupsAddThingToThingGroupRequest(SdkBaseModel):
    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    """The name of the group to which you are adding a thing."""

    thing_group_arn: Optional[str] = Field(default=UNSET, alias="thingGroupArn")
    """The ARN of the group to which you are adding a thing."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing to add to a group."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of the thing to add to a group."""

    override_dynamic_groups: Optional[bool] = Field(default=UNSET, alias="overrideDynamicGroups")
    """Override dynamic thing groups with static thing groups when 10-group limit is reached. If a thing belongs to 10
    thing groups, and one or more of those groups are dynamic thing groups, adding a thing to a static group removes the
    thing from the last dynamic group."""


class ThingGroupsAddThingToThingGroupRequestDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_arn: NotRequired[str]
    thing_name: NotRequired[str]
    thing_arn: NotRequired[str]
    override_dynamic_groups: NotRequired[bool]
