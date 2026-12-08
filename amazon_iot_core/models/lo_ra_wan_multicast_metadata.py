from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoRaWanMulticastMetadata(SdkBaseModel):
    f_port: Optional[int] = Field(default=UNSET, alias="FPort")


class LoRaWanMulticastMetadataDict(TypedDict):
    f_port: NotRequired[int]
