from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GatewayListItem(SdkBaseModel):
    gateway_id: str = Field(alias="GatewayId")
    """The ID of the wireless gateways that you want to add to the list of gateways when sending downlink messages."""

    downlink_frequency: int = Field(alias="DownlinkFrequency")
    """The frequency to use for the gateways when sending a downlink message to the wireless device."""


class GatewayListItemDict(TypedDict):
    gateway_id: str
    downlink_frequency: int
