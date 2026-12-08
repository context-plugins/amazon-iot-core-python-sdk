from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_gateway_metadata import LoRaWanGatewayMetadata, LoRaWanGatewayMetadataDict
from .lo_ra_wan_public_gateway_metadata import LoRaWanPublicGatewayMetadata, LoRaWanPublicGatewayMetadataDict


class LoRaWanDeviceMetadata(SdkBaseModel):
    dev_eui: Optional[str] = Field(default=UNSET, alias="DevEui")
    """The DevEUI value."""

    f_port: Optional[int] = Field(default=UNSET, alias="FPort")
    """The FPort value."""

    data_rate: Optional[int] = Field(default=UNSET, alias="DataRate")
    """The DataRate value."""

    frequency: Optional[int] = Field(default=UNSET, alias="Frequency")
    """The device's channel frequency in Hz."""

    timestamp: Optional[str] = Field(default=UNSET, alias="Timestamp")
    """The date and time of the metadata."""

    gateways: Optional[list[LoRaWanGatewayMetadata]] = Field(default=UNSET, alias="Gateways")
    """Information about the gateways accessed by the device."""

    public_gateways: Optional[list[LoRaWanPublicGatewayMetadata]] = Field(default=UNSET, alias="PublicGateways")
    """Information about the LoRaWAN public network accessed by the device."""


class LoRaWanDeviceMetadataDict(TypedDict):
    dev_eui: NotRequired[str]
    f_port: NotRequired[int]
    data_rate: NotRequired[int]
    frequency: NotRequired[int]
    timestamp: NotRequired[str]
    gateways: NotRequired[list[LoRaWanGatewayMetadataDict]]
    public_gateways: NotRequired[list[LoRaWanPublicGatewayMetadataDict]]
