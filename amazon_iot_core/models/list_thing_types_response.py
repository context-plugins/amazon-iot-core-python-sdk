from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_type_definition import ThingTypeDefinition, ThingTypeDefinitionDict


class ListThingTypesResponse(SdkBaseModel):
    thing_types: Optional[list[ThingTypeDefinition]] = Field(default=UNSET, alias="thingTypes")
    """The thing types."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Will not be returned if operation has returned all results."""


class ListThingTypesResponseDict(TypedDict):
    thing_types: NotRequired[list[ThingTypeDefinitionDict]]
    next_token: NotRequired[str]
