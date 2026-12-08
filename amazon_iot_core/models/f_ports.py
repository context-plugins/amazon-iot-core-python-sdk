from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_config import ApplicationConfig, ApplicationConfigDict
from .positioning_aws_io_t_wireless_devices_api import (
    PositioningAwsIoTWirelessDevicesApi,
    PositioningAwsIoTWirelessDevicesApiDict,
)


class FPorts(SdkBaseModel):
    fuota: Optional[int] = Field(default=UNSET, alias="Fuota")
    multicast: Optional[int] = Field(default=UNSET, alias="Multicast")
    clock_sync: Optional[int] = Field(default=UNSET, alias="ClockSync")
    positioning: Optional[PositioningAwsIoTWirelessDevicesApi] = Field(default=UNSET, alias="Positioning")
    applications: Optional[list[ApplicationConfig]] = Field(default=UNSET, alias="Applications")
    """Optional LoRaWAN application information, which can be used for geolocation."""


class FPortsDict(TypedDict):
    fuota: NotRequired[int]
    multicast: NotRequired[int]
    clock_sync: NotRequired[int]
    positioning: NotRequired[PositioningAwsIoTWirelessDevicesApiDict]
    applications: NotRequired[list[ApplicationConfigDict]]
