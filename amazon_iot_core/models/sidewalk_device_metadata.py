from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.battery_level import BatteryLevelOrStr
from .enums.device_state import DeviceStateOrStr
from .enums.event_aws_io_t_operations_api import EventAwsIoTOperationsApiOrStr


class SidewalkDeviceMetadata(SdkBaseModel):
    rssi: Optional[int] = Field(default=UNSET, alias="Rssi")
    """The RSSI value."""

    battery_level: Optional[BatteryLevelOrStr] = Field(default=UNSET, alias="BatteryLevel")
    """Sidewalk device battery level."""

    event: Optional[EventAwsIoTOperationsApiOrStr] = Field(default=UNSET, alias="Event")
    """Sidewalk device status notification."""

    device_state: Optional[DeviceStateOrStr] = Field(default=UNSET, alias="DeviceState")
    """Device state defines the device status of sidewalk device."""


class SidewalkDeviceMetadataDict(TypedDict):
    rssi: NotRequired[int]
    battery_level: NotRequired[BatteryLevelOrStr]
    event: NotRequired[EventAwsIoTOperationsApiOrStr]
    device_state: NotRequired[DeviceStateOrStr]
