from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_gateway import LoRaWanGateway, LoRaWanGatewayDict


class WirelessGatewayStatistics(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the wireless gateway reporting the data."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the resource."""

    lo_ra_wan: Optional[LoRaWanGateway] = Field(default=UNSET, alias="LoRaWAN")
    last_uplink_received_at: Optional[str] = Field(default=UNSET, alias="LastUplinkReceivedAt")
    """The date and time when the most recent uplink was received. This value is only valid for 3 months."""


class WirelessGatewayStatisticsDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanGatewayDict]
    last_uplink_received_at: NotRequired[str]
