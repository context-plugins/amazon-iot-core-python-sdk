from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_name_and_arn import GroupNameAndArn, GroupNameAndArnDict


class ListThingGroupsResponse(SdkBaseModel):
    thing_groups: Optional[list[GroupNameAndArn]] = Field(default=UNSET, alias="thingGroups")
    """The thing groups."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results. Will not be returned if operation has returned all results."""


class ListThingGroupsResponseDict(TypedDict):
    thing_groups: NotRequired[list[GroupNameAndArnDict]]
    next_token: NotRequired[str]
