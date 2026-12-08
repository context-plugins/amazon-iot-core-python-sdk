from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.thing_principal_type import ThingPrincipalTypeOrStr


class PrincipalThingObject(SdkBaseModel):
    thing_name: str = Field(alias="thingName")
    """The name of the thing."""

    thing_principal_type: Optional[ThingPrincipalTypeOrStr] = Field(default=UNSET, alias="thingPrincipalType")
    """The type of the relation you want to specify when you attach a principal to a thing. The value defaults to
    NON_EXCLUSIVE_THING. EXCLUSIVE_THING - Attaches the specified principal to the specified thing, exclusively. The
    thing will be the only thing that’s attached to the principal. NON_EXCLUSIVE_THING - Attaches the specified
    principal to the specified thing. Multiple things can be attached to the principal."""


class PrincipalThingObjectDict(TypedDict):
    thing_name: str
    thing_principal_type: NotRequired[ThingPrincipalTypeOrStr]
