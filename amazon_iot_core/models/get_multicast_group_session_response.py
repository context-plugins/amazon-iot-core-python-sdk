from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_multicast_session import LoRaWanMulticastSession, LoRaWanMulticastSessionDict


class GetMulticastGroupSessionResponse(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanMulticastSession] = Field(default=UNSET, alias="LoRaWAN")


class GetMulticastGroupSessionResponseDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanMulticastSessionDict]
