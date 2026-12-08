from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSidewalkListDevice(str, Enum):
    """The status of the Sidewalk devices, such as provisioned or registered."""

    PROVISIONED = "PROVISIONED"
    REGISTERED = "REGISTERED"
    ACTIVATED = "ACTIVATED"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


StatusSidewalkListDeviceOrStr: TypeAlias = Annotated[
    StatusSidewalkListDevice | str, open_enum_validator(StatusSidewalkListDevice)
]
