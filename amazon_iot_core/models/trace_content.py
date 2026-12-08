from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr
from .enums.multicast_frame_info import MulticastFrameInfoOrStr
from .enums.wireless_device_frame_info import WirelessDeviceFrameInfoOrStr


class TraceContent(SdkBaseModel):
    wireless_device_frame_info: Optional[WirelessDeviceFrameInfoOrStr] = Field(
        default=UNSET, alias="WirelessDeviceFrameInfo"
    )
    log_level: Optional[LogLevelAwsIoTLogLevelsApiOrStr] = Field(default=UNSET, alias="LogLevel")
    multicast_frame_info: Optional[MulticastFrameInfoOrStr] = Field(default=UNSET, alias="MulticastFrameInfo")


class TraceContentDict(TypedDict):
    wireless_device_frame_info: NotRequired[WirelessDeviceFrameInfoOrStr]
    log_level: NotRequired[LogLevelAwsIoTLogLevelsApiOrStr]
    multicast_frame_info: NotRequired[MulticastFrameInfoOrStr]
