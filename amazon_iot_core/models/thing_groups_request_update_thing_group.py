from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_group_properties import ThingGroupProperties, ThingGroupPropertiesDict


class ThingGroupsRequestUpdateThingGroup(SdkBaseModel):
    thing_group_properties: ThingGroupProperties = Field(alias="thingGroupProperties")
    expected_version: Optional[int] = Field(default=UNSET, alias="expectedVersion")
    """The expected version of the thing group. If this does not match the version of the thing group being updated, the
    update will fail."""


class ThingGroupsRequestUpdateThingGroupDict(TypedDict):
    thing_group_properties: ThingGroupPropertiesDict
    expected_version: NotRequired[int]
