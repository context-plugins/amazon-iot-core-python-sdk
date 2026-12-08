from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingGroupsRemoveThingFromThingGroupRequest(SdkBaseModel):
    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    """The group name."""

    thing_group_arn: Optional[str] = Field(default=UNSET, alias="thingGroupArn")
    """The group ARN."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing to remove from the group."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of the thing to remove from the group."""


class ThingGroupsRemoveThingFromThingGroupRequestDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_arn: NotRequired[str]
    thing_name: NotRequired[str]
    thing_arn: NotRequired[str]
