from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wireless_device_statistics import WirelessDeviceStatistics, WirelessDeviceStatisticsDict


class ListWirelessDevicesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    wireless_device_list: Optional[list[WirelessDeviceStatistics]] = Field(default=UNSET, alias="WirelessDeviceList")
    """The ID of the wireless device."""


class ListWirelessDevicesResponseDict(TypedDict):
    next_token: NotRequired[str]
    wireless_device_list: NotRequired[list[WirelessDeviceStatisticsDict]]
