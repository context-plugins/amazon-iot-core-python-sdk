from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsIoTLogLevelsApi(str, Enum):
    """The wireless device type."""

    SIDEWALK = "Sidewalk"
    LO_RA_WAN = "LoRaWAN"

    __str__ = str.__str__


TypeAwsIoTLogLevelsApiOrStr: TypeAlias = Annotated[
    TypeAwsIoTLogLevelsApi | str, open_enum_validator(TypeAwsIoTLogLevelsApi)
]
