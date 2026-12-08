from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoRaWanPublicGatewayMetadata(SdkBaseModel):
    provider_net_id: Optional[str] = Field(default=UNSET, alias="ProviderNetId")
    """The ID of the LoRaWAN public network provider."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the gateways that are operated by the network provider."""

    rssi: Optional[float] = Field(default=UNSET, alias="Rssi")
    """The RSSI (received signal strength indicator) value."""

    snr: Optional[float] = Field(default=UNSET, alias="Snr")
    """The SNR (signal to noise ratio) value."""

    rf_region: Optional[str] = Field(default=UNSET, alias="RfRegion")
    dl_allowed: Optional[bool] = Field(default=UNSET, alias="DlAllowed")
    """Boolean that indicates whether downlink is allowed using the network."""


class LoRaWanPublicGatewayMetadataDict(TypedDict):
    provider_net_id: NotRequired[str]
    id: NotRequired[str]
    rssi: NotRequired[float]
    snr: NotRequired[float]
    rf_region: NotRequired[str]
    dl_allowed: NotRequired[bool]
