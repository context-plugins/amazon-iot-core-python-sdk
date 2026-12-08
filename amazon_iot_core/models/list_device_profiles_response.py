from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_profile import DeviceProfile, DeviceProfileDict


class ListDeviceProfilesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    device_profile_list: Optional[list[DeviceProfile]] = Field(default=UNSET, alias="DeviceProfileList")
    """The list of device profiles."""


class ListDeviceProfilesResponseDict(TypedDict):
    next_token: NotRequired[str]
    device_profile_list: NotRequired[list[DeviceProfileDict]]
