from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .lo_ra_wan_multicast_get import LoRaWanMulticastGet, LoRaWanMulticastGetDict


class GetMulticastGroupResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    id: Optional[str] = Field(default=UNSET, alias="Id")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    status: Optional[str] = Field(default=UNSET, alias="Status")
    lo_ra_wan: Optional[LoRaWanMulticastGet] = Field(default=UNSET, alias="LoRaWAN")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")


class GetMulticastGroupResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanMulticastGetDict]
    created_at: NotRequired[RFC3339DateTime]
