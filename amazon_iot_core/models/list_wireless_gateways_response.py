from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wireless_gateway_statistics import WirelessGatewayStatistics, WirelessGatewayStatisticsDict


class ListWirelessGatewaysResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    wireless_gateway_list: Optional[list[WirelessGatewayStatistics]] = Field(default=UNSET, alias="WirelessGatewayList")
    """The ID of the wireless gateway."""


class ListWirelessGatewaysResponseDict(TypedDict):
    next_token: NotRequired[str]
    wireless_gateway_list: NotRequired[list[WirelessGatewayStatisticsDict]]
