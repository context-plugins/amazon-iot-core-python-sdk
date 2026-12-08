from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_type_properties import ThingTypeProperties, ThingTypePropertiesDict


class ThingTypesRequestUpdateThingType(SdkBaseModel):
    thing_type_properties: Optional[ThingTypeProperties] = Field(default=UNSET, alias="thingTypeProperties")


class ThingTypesRequestUpdateThingTypeDict(TypedDict):
    thing_type_properties: NotRequired[ThingTypePropertiesDict]
