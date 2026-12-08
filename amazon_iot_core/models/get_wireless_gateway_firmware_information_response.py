from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_gateway_current_version import LoRaWanGatewayCurrentVersion, LoRaWanGatewayCurrentVersionDict


class GetWirelessGatewayFirmwareInformationResponse(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanGatewayCurrentVersion] = Field(default=UNSET, alias="LoRaWAN")


class GetWirelessGatewayFirmwareInformationResponseDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanGatewayCurrentVersionDict]
