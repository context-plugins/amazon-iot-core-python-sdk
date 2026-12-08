from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_gateway_version import LoRaWanGatewayVersion, LoRaWanGatewayVersionDict


class LoRaWanUpdateGatewayTaskCreate(SdkBaseModel):
    update_signature: Optional[str] = Field(default=UNSET, alias="UpdateSignature")
    """The signature used to verify the update firmware."""

    sig_key_crc: Optional[int] = Field(default=UNSET, alias="SigKeyCrc")
    """The CRC of the signature private key to check."""

    current_version: Optional[LoRaWanGatewayVersion] = Field(default=UNSET, alias="CurrentVersion")
    update_version: Optional[LoRaWanGatewayVersion] = Field(default=UNSET, alias="UpdateVersion")


class LoRaWanUpdateGatewayTaskCreateDict(TypedDict):
    update_signature: NotRequired[str]
    sig_key_crc: NotRequired[int]
    current_version: NotRequired[LoRaWanGatewayVersionDict]
    update_version: NotRequired[LoRaWanGatewayVersionDict]
