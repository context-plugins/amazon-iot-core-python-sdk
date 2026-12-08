from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThingsInThingGroupResponse(SdkBaseModel):
    things: Optional[list[str]] = UNSET
    """The things in the specified thing group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListThingsInThingGroupResponseDict(TypedDict):
    things: NotRequired[list[str]]
    next_token: NotRequired[str]
