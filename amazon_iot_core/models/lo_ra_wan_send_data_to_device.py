from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .participating_gateways import ParticipatingGateways, ParticipatingGatewaysDict


class LoRaWanSendDataToDevice(SdkBaseModel):
    f_port: Optional[int] = Field(default=UNSET, alias="FPort")
    participating_gateways: Optional[ParticipatingGateways] = Field(default=UNSET, alias="ParticipatingGateways")


class LoRaWanSendDataToDeviceDict(TypedDict):
    f_port: NotRequired[int]
    participating_gateways: NotRequired[ParticipatingGatewaysDict]
