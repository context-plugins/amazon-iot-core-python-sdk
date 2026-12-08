from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_log_target_configuration import LogLevelLogTargetConfigurationOrStr
from .log_target import LogTarget, LogTargetDict


class LogTargetConfiguration(SdkBaseModel):
    log_target: Optional[LogTarget] = Field(default=UNSET, alias="logTarget")
    log_level: Optional[LogLevelLogTargetConfigurationOrStr] = Field(default=UNSET, alias="logLevel")
    """The logging level."""


class LogTargetConfigurationDict(TypedDict):
    log_target: NotRequired[LogTargetDict]
    log_level: NotRequired[LogLevelLogTargetConfigurationOrStr]
