from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_log_level import DefaultLogLevelOrStr
from .fuota_task_log_option import FuotaTaskLogOption, FuotaTaskLogOptionDict
from .wireless_device_log_option import WirelessDeviceLogOption, WirelessDeviceLogOptionDict
from .wireless_gateway_log_option import WirelessGatewayLogOption, WirelessGatewayLogOptionDict


class GetLogLevelsByResourceTypesResponse(SdkBaseModel):
    default_log_level: Optional[DefaultLogLevelOrStr] = Field(default=UNSET, alias="DefaultLogLevel")
    wireless_gateway_log_options: Optional[list[WirelessGatewayLogOption]] = Field(
        default=UNSET, alias="WirelessGatewayLogOptions"
    )
    wireless_device_log_options: Optional[list[WirelessDeviceLogOption]] = Field(
        default=UNSET, alias="WirelessDeviceLogOptions"
    )
    fuota_task_log_options: Optional[list[FuotaTaskLogOption]] = Field(default=UNSET, alias="FuotaTaskLogOptions")


class GetLogLevelsByResourceTypesResponseDict(TypedDict):
    default_log_level: NotRequired[DefaultLogLevelOrStr]
    wireless_gateway_log_options: NotRequired[list[WirelessGatewayLogOptionDict]]
    wireless_device_log_options: NotRequired[list[WirelessDeviceLogOptionDict]]
    fuota_task_log_options: NotRequired[list[FuotaTaskLogOptionDict]]
