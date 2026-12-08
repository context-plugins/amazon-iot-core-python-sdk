from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wireless_metadata import WirelessMetadata, WirelessMetadataDict


class WirelessDevicesDataRequest(SdkBaseModel):
    transmit_mode: int = Field(alias="TransmitMode")
    """The transmit mode to use to send data to the wireless device. Can be: 0 for UM (unacknowledge mode) or 1 for AM
    (acknowledge mode)."""

    payload_data: str = Field(alias="PayloadData")
    wireless_metadata: Optional[WirelessMetadata] = Field(default=UNSET, alias="WirelessMetadata")


class WirelessDevicesDataRequestDict(TypedDict):
    transmit_mode: int
    payload_data: str
    wireless_metadata: NotRequired[WirelessMetadataDict]
