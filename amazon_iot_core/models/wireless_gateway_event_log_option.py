from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.event import EventOrStr
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr


class WirelessGatewayEventLogOption(SdkBaseModel):
    event: EventOrStr = Field(alias="Event")
    log_level: LogLevelAwsIoTLogLevelsApiOrStr = Field(alias="LogLevel")


class WirelessGatewayEventLogOptionDict(TypedDict):
    event: EventOrStr
    log_level: LogLevelAwsIoTLogLevelsApiOrStr
