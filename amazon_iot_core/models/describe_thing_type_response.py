from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_type_metadata import ThingTypeMetadata, ThingTypeMetadataDict
from .thing_type_properties import ThingTypeProperties, ThingTypePropertiesDict


class DescribeThingTypeResponse(SdkBaseModel):
    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    """The name of the thing type."""

    thing_type_id: Optional[str] = Field(default=UNSET, alias="thingTypeId")
    """The thing type ID."""

    thing_type_arn: Optional[str] = Field(default=UNSET, alias="thingTypeArn")
    """The thing type ARN."""

    thing_type_properties: Optional[ThingTypeProperties] = Field(default=UNSET, alias="thingTypeProperties")
    thing_type_metadata: Optional[ThingTypeMetadata] = Field(default=UNSET, alias="thingTypeMetadata")


class DescribeThingTypeResponseDict(TypedDict):
    thing_type_name: NotRequired[str]
    thing_type_id: NotRequired[str]
    thing_type_arn: NotRequired[str]
    thing_type_properties: NotRequired[ThingTypePropertiesDict]
    thing_type_metadata: NotRequired[ThingTypeMetadataDict]
