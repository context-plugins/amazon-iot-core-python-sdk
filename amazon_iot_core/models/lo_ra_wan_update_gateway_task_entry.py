from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_gateway_version import LoRaWanGatewayVersion, LoRaWanGatewayVersionDict


class LoRaWanUpdateGatewayTaskEntry(SdkBaseModel):
    current_version: Optional[LoRaWanGatewayVersion] = Field(default=UNSET, alias="CurrentVersion")
    update_version: Optional[LoRaWanGatewayVersion] = Field(default=UNSET, alias="UpdateVersion")


class LoRaWanUpdateGatewayTaskEntryDict(TypedDict):
    current_version: NotRequired[LoRaWanGatewayVersionDict]
    update_version: NotRequired[LoRaWanGatewayVersionDict]
