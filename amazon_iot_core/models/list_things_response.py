from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_attribute import ThingAttribute, ThingAttributeDict


class ListThingsResponse(SdkBaseModel):
    things: Optional[list[ThingAttribute]] = UNSET
    """The things."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results. Will not be returned if operation has returned all results."""


class ListThingsResponseDict(TypedDict):
    things: NotRequired[list[ThingAttributeDict]]
    next_token: NotRequired[str]
