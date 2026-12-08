from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_principal_object import ThingPrincipalObject, ThingPrincipalObjectDict


class ListThingPrincipalsV2Response(SdkBaseModel):
    thing_principal_objects: Optional[list[ThingPrincipalObject]] = Field(default=UNSET, alias="thingPrincipalObjects")
    """A list of thingPrincipalObject that represents the principal and the type of relation it has with the thing."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListThingPrincipalsV2ResponseDict(TypedDict):
    thing_principal_objects: NotRequired[list[ThingPrincipalObjectDict]]
    next_token: NotRequired[str]
