from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_gateway_version import LoRaWanGatewayVersion, LoRaWanGatewayVersionDict


class LoRaWanGatewayCurrentVersion(SdkBaseModel):
    current_version: Optional[LoRaWanGatewayVersion] = Field(default=UNSET, alias="CurrentVersion")


class LoRaWanGatewayCurrentVersionDict(TypedDict):
    current_version: NotRequired[LoRaWanGatewayVersionDict]
