from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_profile import ServiceProfile, ServiceProfileDict


class ListServiceProfilesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    service_profile_list: Optional[list[ServiceProfile]] = Field(default=UNSET, alias="ServiceProfileList")
    """The list of service profiles."""


class ListServiceProfilesResponseDict(TypedDict):
    next_token: NotRequired[str]
    service_profile_list: NotRequired[list[ServiceProfileDict]]
