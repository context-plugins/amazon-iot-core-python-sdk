from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr


class LogLevelsRequestPutResourceLogLevel(SdkBaseModel):
    log_level: LogLevelAwsIoTLogLevelsApiOrStr = Field(alias="LogLevel")


class LogLevelsRequestPutResourceLogLevelDict(TypedDict):
    log_level: LogLevelAwsIoTLogLevelsApiOrStr
