from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .lo_ra_wan_multicast_session import LoRaWanMulticastSession, LoRaWanMulticastSessionDict


class MulticastGroupsSessionRequest(SdkBaseModel):
    lo_ra_wan: LoRaWanMulticastSession = Field(alias="LoRaWAN")


class MulticastGroupsSessionRequestDict(TypedDict):
    lo_ra_wan: LoRaWanMulticastSessionDict
