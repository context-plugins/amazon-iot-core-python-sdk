from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTWirelessDevicesApi(str, Enum):
    """The Sidewalk device status, such as provisioned or registered."""

    PROVISIONED = "PROVISIONED"
    REGISTERED = "REGISTERED"
    ACTIVATED = "ACTIVATED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


StatusAwsIoTWirelessDevicesApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTWirelessDevicesApi | str, open_enum_validator(StatusAwsIoTWirelessDevicesApi)
]
