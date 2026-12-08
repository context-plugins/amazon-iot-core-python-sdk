from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentifierTypeAwsIoTWirelessDevicesApi(str, Enum):
    WIRELESS_DEVICE_ID = "WirelessDeviceId"
    DEV_EUI = "DevEui"
    THING_NAME = "ThingName"
    SIDEWALK_MANUFACTURING_SN = "SidewalkManufacturingSn"

    __str__ = str.__str__


IdentifierTypeAwsIoTWirelessDevicesApiOrStr: TypeAlias = Annotated[
    IdentifierTypeAwsIoTWirelessDevicesApi | str, open_enum_validator(IdentifierTypeAwsIoTWirelessDevicesApi)
]
