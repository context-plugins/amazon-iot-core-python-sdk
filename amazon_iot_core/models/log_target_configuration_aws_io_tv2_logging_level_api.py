from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_aws_io_t_logging_options_api import LogLevelAwsIoTLoggingOptionsApiOrStr
from .log_target import LogTarget, LogTargetDict


class LogTargetConfigurationAwsIoTV2LoggingLevelApi(SdkBaseModel):
    log_target: Optional[LogTarget] = Field(default=UNSET, alias="logTarget")
    log_level: Optional[LogLevelAwsIoTLoggingOptionsApiOrStr] = Field(default=UNSET, alias="logLevel")
    """The logging level."""


class LogTargetConfigurationAwsIoTV2LoggingLevelApiDict(TypedDict):
    log_target: NotRequired[LogTargetDict]
    log_level: NotRequired[LogLevelAwsIoTLoggingOptionsApiOrStr]
