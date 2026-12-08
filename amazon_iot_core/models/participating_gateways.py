from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.downlink_mode import DownlinkModeOrStr
from .gateway_list_item import GatewayListItem, GatewayListItemDict


class ParticipatingGateways(SdkBaseModel):
    downlink_mode: DownlinkModeOrStr = Field(alias="DownlinkMode")
    """Indicates whether to send the downlink message in sequential mode or concurrent mode, or to use only the chosen
    gateways from the previous uplink message transmission."""

    gateway_list: list[GatewayListItem] = Field(alias="GatewayList")
    """The list of gateways that you want to use for sending the downlink data traffic."""

    transmission_interval: int = Field(alias="TransmissionInterval")
    """The duration of time for which AWS IoT Core for LoRaWAN will wait before transmitting the payload to the next
    gateway."""


class ParticipatingGatewaysDict(TypedDict):
    downlink_mode: DownlinkModeOrStr
    gateway_list: list[GatewayListItemDict]
    transmission_interval: int
