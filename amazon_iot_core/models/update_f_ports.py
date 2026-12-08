from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_config import ApplicationConfig, ApplicationConfigDict
from .positioning_aws_io_t_wireless_devices_api import (
    PositioningAwsIoTWirelessDevicesApi,
    PositioningAwsIoTWirelessDevicesApiDict,
)


class UpdateFPorts(SdkBaseModel):
    positioning: Optional[PositioningAwsIoTWirelessDevicesApi] = Field(default=UNSET, alias="Positioning")
    applications: Optional[list[ApplicationConfig]] = Field(default=UNSET, alias="Applications")
    """LoRaWAN application, which can be used for geolocation by activating positioning."""


class UpdateFPortsDict(TypedDict):
    positioning: NotRequired[PositioningAwsIoTWirelessDevicesApiDict]
    applications: NotRequired[list[ApplicationConfigDict]]
