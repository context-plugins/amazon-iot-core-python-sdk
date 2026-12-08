from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr


class FuotaTaskEventLogOption(SdkBaseModel):
    event: Literal["Fuota"] = Field(default="Fuota", alias="Event")
    log_level: LogLevelAwsIoTLogLevelsApiOrStr = Field(alias="LogLevel")


class FuotaTaskEventLogOptionDict(TypedDict):
    event: Literal["Fuota"]
    log_level: LogLevelAwsIoTLogLevelsApiOrStr
