from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessDeviceType(str, Enum):
    SIDEWALK = "Sidewalk"
    LO_RA_WAN = "LoRaWAN"

    __str__ = str.__str__


WirelessDeviceTypeOrStr: TypeAlias = Annotated[WirelessDeviceType | str, open_enum_validator(WirelessDeviceType)]
