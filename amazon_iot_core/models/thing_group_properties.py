from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_payload import AttributePayload, AttributePayloadDict


class ThingGroupProperties(SdkBaseModel):
    thing_group_description: Optional[str] = Field(default=UNSET, alias="thingGroupDescription")
    """The thing group description."""

    attribute_payload: Optional[AttributePayload] = Field(default=UNSET, alias="attributePayload")


class ThingGroupPropertiesDict(TypedDict):
    thing_group_description: NotRequired[str]
    attribute_payload: NotRequired[AttributePayloadDict]
