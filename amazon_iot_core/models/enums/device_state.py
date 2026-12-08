from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceState(str, Enum):
    """Device state defines the device status of sidewalk device."""

    PROVISIONED = "Provisioned"
    REGISTERED_NOT_SEEN = "RegisteredNotSeen"
    REGISTERED_REACHABLE = "RegisteredReachable"
    REGISTERED_UNREACHABLE = "RegisteredUnreachable"

    __str__ = str.__str__


DeviceStateOrStr: TypeAlias = Annotated[DeviceState | str, open_enum_validator(DeviceState)]
