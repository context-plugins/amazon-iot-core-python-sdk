from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateThingGroupResponse(SdkBaseModel):
    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    """The thing group name."""

    thing_group_arn: Optional[str] = Field(default=UNSET, alias="thingGroupArn")
    """The thing group ARN."""

    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")
    """The thing group ID."""


class CreateThingGroupResponseDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_arn: NotRequired[str]
    thing_group_id: NotRequired[str]
