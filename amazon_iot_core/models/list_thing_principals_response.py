from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThingPrincipalsResponse(SdkBaseModel):
    principals: Optional[list[str]] = UNSET
    """The principals associated with the thing."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListThingPrincipalsResponseDict(TypedDict):
    principals: NotRequired[list[str]]
    next_token: NotRequired[str]
