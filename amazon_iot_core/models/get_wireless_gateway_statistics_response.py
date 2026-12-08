from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.connection_status import ConnectionStatusOrStr


class GetWirelessGatewayStatisticsResponse(SdkBaseModel):
    wireless_gateway_id: Optional[str] = Field(default=UNSET, alias="WirelessGatewayId")
    """The ID of the wireless gateway."""

    last_uplink_received_at: Optional[str] = Field(default=UNSET, alias="LastUplinkReceivedAt")
    """The date and time when the most recent uplink was received. This value is only valid for 3 months."""

    connection_status: Optional[ConnectionStatusOrStr] = Field(default=UNSET, alias="ConnectionStatus")
    """The connection status of the wireless gateway."""


class GetWirelessGatewayStatisticsResponseDict(TypedDict):
    wireless_gateway_id: NotRequired[str]
    last_uplink_received_at: NotRequired[str]
    connection_status: NotRequired[ConnectionStatusOrStr]
