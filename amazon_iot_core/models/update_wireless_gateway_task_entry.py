from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_update_gateway_task_entry import LoRaWanUpdateGatewayTaskEntry, LoRaWanUpdateGatewayTaskEntryDict


class UpdateWirelessGatewayTaskEntry(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the new wireless gateway task entry."""

    lo_ra_wan: Optional[LoRaWanUpdateGatewayTaskEntry] = Field(default=UNSET, alias="LoRaWAN")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""


class UpdateWirelessGatewayTaskEntryDict(TypedDict):
    id: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanUpdateGatewayTaskEntryDict]
    arn: NotRequired[str]
