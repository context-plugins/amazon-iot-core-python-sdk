from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.log_level_v2_logging_level_request import LogLevelV2LoggingLevelRequestOrStr
from .log_target import LogTarget, LogTargetDict


class V2LoggingLevelRequest(SdkBaseModel):
    log_target: LogTarget = Field(alias="logTarget")
    log_level: LogLevelV2LoggingLevelRequestOrStr = Field(alias="logLevel")
    """The log level."""


class V2LoggingLevelRequestDict(TypedDict):
    log_target: LogTargetDict
    log_level: LogLevelV2LoggingLevelRequestOrStr
