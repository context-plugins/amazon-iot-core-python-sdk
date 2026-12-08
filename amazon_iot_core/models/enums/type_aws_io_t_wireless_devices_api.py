from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsIoTWirelessDevicesApi(str, Enum):
    """Application type, which can be specified to obtain real-time position information of your LoRaWAN device."""

    SEMTECH_GEOLOCATION = "SemtechGeolocation"

    __str__ = str.__str__


TypeAwsIoTWirelessDevicesApiOrStr: TypeAlias = Annotated[
    TypeAwsIoTWirelessDevicesApi | str, open_enum_validator(TypeAwsIoTWirelessDevicesApi)
]
