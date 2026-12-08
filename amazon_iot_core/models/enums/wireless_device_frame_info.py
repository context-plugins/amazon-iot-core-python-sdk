from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessDeviceFrameInfo(str, Enum):
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


WirelessDeviceFrameInfoOrStr: TypeAlias = Annotated[
    WirelessDeviceFrameInfo | str, open_enum_validator(WirelessDeviceFrameInfo)
]
