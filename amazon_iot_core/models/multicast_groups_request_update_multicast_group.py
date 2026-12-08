from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_multicast import LoRaWanMulticast, LoRaWanMulticastDict


class MulticastGroupsRequestUpdateMulticastGroup(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    lo_ra_wan: Optional[LoRaWanMulticast] = Field(default=UNSET, alias="LoRaWAN")


class MulticastGroupsRequestUpdateMulticastGroupDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanMulticastDict]
