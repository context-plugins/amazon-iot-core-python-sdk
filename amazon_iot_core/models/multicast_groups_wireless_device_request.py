from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MulticastGroupsWirelessDeviceRequest(SdkBaseModel):
    wireless_device_id: str = Field(alias="WirelessDeviceId")


class MulticastGroupsWirelessDeviceRequestDict(TypedDict):
    wireless_device_id: str
