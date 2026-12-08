from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr
from .enums.type_aws_io_t_log_levels_api import TypeAwsIoTLogLevelsApiOrStr
from .wireless_device_event_log_option import WirelessDeviceEventLogOption, WirelessDeviceEventLogOptionDict


class WirelessDeviceLogOption(SdkBaseModel):
    type_: TypeAwsIoTLogLevelsApiOrStr = Field(alias="Type")
    """The wireless device type."""

    log_level: LogLevelAwsIoTLogLevelsApiOrStr = Field(alias="LogLevel")
    events: Optional[list[WirelessDeviceEventLogOption]] = Field(default=UNSET, alias="Events")


class WirelessDeviceLogOptionDict(TypedDict):
    type_: TypeAwsIoTLogLevelsApiOrStr
    log_level: LogLevelAwsIoTLogLevelsApiOrStr
    events: NotRequired[list[WirelessDeviceEventLogOptionDict]]
