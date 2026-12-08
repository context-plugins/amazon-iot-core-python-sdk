from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoRaWanGatewayMetadata(SdkBaseModel):
    gateway_eui: Optional[str] = Field(default=UNSET, alias="GatewayEui")
    """The gateway's EUI value."""

    snr: Optional[float] = Field(default=UNSET, alias="Snr")
    """The SNR value."""

    rssi: Optional[float] = Field(default=UNSET, alias="Rssi")
    """The RSSI value."""


class LoRaWanGatewayMetadataDict(TypedDict):
    gateway_eui: NotRequired[str]
    snr: NotRequired[float]
    rssi: NotRequired[float]
