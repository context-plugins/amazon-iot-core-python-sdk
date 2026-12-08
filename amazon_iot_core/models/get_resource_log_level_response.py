from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr


class GetResourceLogLevelResponse(SdkBaseModel):
    log_level: Optional[LogLevelAwsIoTLogLevelsApiOrStr] = Field(default=UNSET, alias="LogLevel")


class GetResourceLogLevelResponseDict(TypedDict):
    log_level: NotRequired[LogLevelAwsIoTLogLevelsApiOrStr]
