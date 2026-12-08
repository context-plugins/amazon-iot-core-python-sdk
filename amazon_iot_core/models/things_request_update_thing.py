from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_payload import AttributePayload, AttributePayloadDict


class ThingsRequestUpdateThing(SdkBaseModel):
    thing_type_name: Optional[str] = Field(default=UNSET, alias="thingTypeName")
    """The name of the thing type."""

    attribute_payload: Optional[AttributePayload] = Field(default=UNSET, alias="attributePayload")
    expected_version: Optional[int] = Field(default=UNSET, alias="expectedVersion")
    """The expected version of the thing record in the registry. If the version of the record in the registry does not
    match the expected version specified in the request, the UpdateThing request is rejected with a
    VersionConflictException."""

    remove_thing_type: Optional[bool] = Field(default=UNSET, alias="removeThingType")
    """Remove a thing type association. If true, the association is removed."""


class ThingsRequestUpdateThingDict(TypedDict):
    thing_type_name: NotRequired[str]
    attribute_payload: NotRequired[AttributePayloadDict]
    expected_version: NotRequired[int]
    remove_thing_type: NotRequired[bool]
