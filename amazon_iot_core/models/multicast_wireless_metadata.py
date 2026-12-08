from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_multicast_metadata import LoRaWanMulticastMetadata, LoRaWanMulticastMetadataDict


class MulticastWirelessMetadata(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanMulticastMetadata] = Field(default=UNSET, alias="LoRaWAN")


class MulticastWirelessMetadataDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanMulticastMetadataDict]
