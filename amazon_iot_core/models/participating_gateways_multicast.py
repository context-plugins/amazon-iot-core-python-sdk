from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ParticipatingGatewaysMulticast(SdkBaseModel):
    gateway_list: Optional[list[str]] = Field(default=UNSET, alias="GatewayList")
    """The list of gateways that you want to use for sending the multicast downlink message. Each downlink message will
    be sent to all the gateways in the list in the order that you provided. If the gateway list is empty, then AWS IoT
    Core for LoRaWAN chooses the gateways that were most recently used by the devices to send an uplink message."""

    transmission_interval: Optional[int] = Field(default=UNSET, alias="TransmissionInterval")
    """The duration of time in milliseconds for which AWS IoT Core for LoRaWAN will wait before transmitting the
    multicast payload to the next gateway in the list."""


class ParticipatingGatewaysMulticastDict(TypedDict):
    gateway_list: NotRequired[list[str]]
    transmission_interval: NotRequired[int]
