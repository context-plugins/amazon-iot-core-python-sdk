from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.event_wireless_device_event_log_option import EventWirelessDeviceEventLogOptionOrStr
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr


class WirelessDeviceEventLogOption(SdkBaseModel):
    event: EventWirelessDeviceEventLogOptionOrStr = Field(alias="Event")
    log_level: LogLevelAwsIoTLogLevelsApiOrStr = Field(alias="LogLevel")


class WirelessDeviceEventLogOptionDict(TypedDict):
    event: EventWirelessDeviceEventLogOptionOrStr
    log_level: LogLevelAwsIoTLogLevelsApiOrStr
