from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .multicast_wireless_metadata import MulticastWirelessMetadata, MulticastWirelessMetadataDict


class MulticastGroupsDataRequest(SdkBaseModel):
    payload_data: str = Field(alias="PayloadData")
    wireless_metadata: MulticastWirelessMetadata = Field(alias="WirelessMetadata")


class MulticastGroupsDataRequestDict(TypedDict):
    payload_data: str
    wireless_metadata: MulticastWirelessMetadataDict
