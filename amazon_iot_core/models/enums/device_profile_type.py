from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceProfileType(str, Enum):
    SIDEWALK = "Sidewalk"
    LO_RA_WAN = "LoRaWAN"

    __str__ = str.__str__


DeviceProfileTypeOrStr: TypeAlias = Annotated[DeviceProfileType | str, open_enum_validator(DeviceProfileType)]
