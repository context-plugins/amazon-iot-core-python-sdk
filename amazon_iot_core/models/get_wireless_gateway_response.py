from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_gateway import LoRaWanGateway, LoRaWanGatewayDict


class GetWirelessGatewayResponse(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the wireless gateway."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the resource."""

    lo_ra_wan: Optional[LoRaWanGateway] = Field(default=UNSET, alias="LoRaWAN")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""

    thing_name: Optional[str] = Field(default=UNSET, alias="ThingName")
    """The name of the thing associated with the wireless gateway. The value is empty if a thing isn't associated with
    the gateway."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="ThingArn")
    """The ARN of the thing associated with the wireless gateway."""


class GetWirelessGatewayResponseDict(TypedDict):
    name: NotRequired[str]
    id: NotRequired[str]
    description: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanGatewayDict]
    arn: NotRequired[str]
    thing_name: NotRequired[str]
    thing_arn: NotRequired[str]
