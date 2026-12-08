from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PositioningAwsIoTWirelessDevicesApi(SdkBaseModel):
    clock_sync: Optional[int] = Field(default=UNSET, alias="ClockSync")
    stream: Optional[int] = Field(default=UNSET, alias="Stream")
    gnss: Optional[int] = Field(default=UNSET, alias="Gnss")


class PositioningAwsIoTWirelessDevicesApiDict(TypedDict):
    clock_sync: NotRequired[int]
    stream: NotRequired[int]
    gnss: NotRequired[int]
