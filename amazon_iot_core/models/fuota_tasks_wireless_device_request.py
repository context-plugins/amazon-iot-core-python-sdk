from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FuotaTasksWirelessDeviceRequest(SdkBaseModel):
    wireless_device_id: str = Field(alias="WirelessDeviceId")


class FuotaTasksWirelessDeviceRequestDict(TypedDict):
    wireless_device_id: str
