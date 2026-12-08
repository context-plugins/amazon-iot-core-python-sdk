from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTunnelsRequest(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the IoT thing associated with the destination device."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return at once."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """To retrieve the next set of results, the nextToken value from a previous response; otherwise null to receive the
    first set of results."""


class ListTunnelsRequestDict(TypedDict):
    thing_name: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
