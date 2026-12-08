from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .principal_thing_object import PrincipalThingObject, PrincipalThingObjectDict


class ListPrincipalThingsV2Response(SdkBaseModel):
    principal_thing_objects: Optional[list[PrincipalThingObject]] = Field(default=UNSET, alias="principalThingObjects")
    """A list of thingPrincipalObject that represents the principal and the type of relation it has with the thing."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListPrincipalThingsV2ResponseDict(TypedDict):
    principal_thing_objects: NotRequired[list[PrincipalThingObjectDict]]
    next_token: NotRequired[str]
