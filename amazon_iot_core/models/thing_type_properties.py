from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mqtt5_configuration import Mqtt5Configuration, Mqtt5ConfigurationDict


class ThingTypeProperties(SdkBaseModel):
    thing_type_description: Optional[str] = Field(default=UNSET, alias="thingTypeDescription")
    """The description of the thing type."""

    searchable_attributes: Optional[list[str]] = Field(default=UNSET, alias="searchableAttributes")
    """A list of searchable thing attribute names."""

    mqtt5_configuration: Optional[Mqtt5Configuration] = Field(default=UNSET, alias="mqtt5Configuration")


class ThingTypePropertiesDict(TypedDict):
    thing_type_description: NotRequired[str]
    searchable_attributes: NotRequired[list[str]]
    mqtt5_configuration: NotRequired[Mqtt5ConfigurationDict]
