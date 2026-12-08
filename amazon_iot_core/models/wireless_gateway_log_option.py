from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_aws_io_t_log_levels_api import LogLevelAwsIoTLogLevelsApiOrStr
from .wireless_gateway_event_log_option import WirelessGatewayEventLogOption, WirelessGatewayEventLogOptionDict


class WirelessGatewayLogOption(SdkBaseModel):
    type_: Literal["LoRaWAN"] = Field(default="LoRaWAN", alias="Type")
    log_level: LogLevelAwsIoTLogLevelsApiOrStr = Field(alias="LogLevel")
    events: Optional[list[WirelessGatewayEventLogOption]] = Field(default=UNSET, alias="Events")


class WirelessGatewayLogOptionDict(TypedDict):
    type_: Literal["LoRaWAN"]
    log_level: LogLevelAwsIoTLogLevelsApiOrStr
    events: NotRequired[list[WirelessGatewayEventLogOptionDict]]
