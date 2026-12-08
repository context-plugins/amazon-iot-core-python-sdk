from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddThingsToThingGroupParams(SdkBaseModel):
    thing_group_names: list[str] = Field(alias="thingGroupNames")
    """The list of groups to which you want to add the things that triggered the mitigation action. You can add a thing
    to a maximum of 10 groups, but you can't add a thing to more than one group in the same hierarchy."""

    override_dynamic_groups: Optional[bool] = Field(default=UNSET, alias="overrideDynamicGroups")
    """Specifies if this mitigation action can move the things that triggered the mitigation action even if they are
    part of one or more dynamic thing groups."""


class AddThingsToThingGroupParamsDict(TypedDict):
    thing_group_names: list[str]
    override_dynamic_groups: NotRequired[bool]
