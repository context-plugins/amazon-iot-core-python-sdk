from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr
from .fuota_task_event_log_option import FuotaTaskEventLogOption, FuotaTaskEventLogOptionDict


class FuotaTaskLogOption(SdkBaseModel):
    type_: Literal["LoRaWAN"] = Field(default="LoRaWAN", alias="Type")
    """The FUOTA task type."""

    log_level: LogLevelAwsIoTLogLevelsApiOrStr = Field(alias="LogLevel")
    events: Optional[list[FuotaTaskEventLogOption]] = Field(default=UNSET, alias="Events")


class FuotaTaskLogOptionDict(TypedDict):
    type_: Literal["LoRaWAN"]
    log_level: LogLevelAwsIoTLogLevelsApiOrStr
    events: NotRequired[list[FuotaTaskEventLogOptionDict]]
