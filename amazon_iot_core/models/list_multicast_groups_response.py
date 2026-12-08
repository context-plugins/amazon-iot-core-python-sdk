from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .multicast_group import MulticastGroup, MulticastGroupDict


class ListMulticastGroupsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """To retrieve the next set of results, the nextToken value from a previous response; otherwise null to receive the
    first set of results."""

    multicast_group_list: Optional[list[MulticastGroup]] = Field(default=UNSET, alias="MulticastGroupList")


class ListMulticastGroupsResponseDict(TypedDict):
    next_token: NotRequired[str]
    multicast_group_list: NotRequired[list[MulticastGroupDict]]
