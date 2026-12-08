from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListThingsInBillingGroupResponse(SdkBaseModel):
    things: Optional[list[str]] = UNSET
    """A list of things in the billing group."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results. Will not be returned if operation has returned all results."""


class ListThingsInBillingGroupResponseDict(TypedDict):
    things: NotRequired[list[str]]
    next_token: NotRequired[str]
