from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_io_t_wireless_devices_api import TypeAwsIoTWirelessDevicesApiOrStr


class ApplicationConfig(SdkBaseModel):
    f_port: Optional[int] = Field(default=UNSET, alias="FPort")
    type_: Optional[TypeAwsIoTWirelessDevicesApiOrStr] = Field(default=UNSET, alias="Type")
    """Application type, which can be specified to obtain real-time position information of your LoRaWAN device."""

    destination_name: Optional[str] = Field(default=UNSET, alias="DestinationName")
    """The name of the position data destination that describes the AWS IoT rule that processes the device's position
    data for use by AWS IoT Core for LoRaWAN."""


class ApplicationConfigDict(TypedDict):
    f_port: NotRequired[int]
    type_: NotRequired[TypeAwsIoTWirelessDevicesApiOrStr]
    destination_name: NotRequired[str]
