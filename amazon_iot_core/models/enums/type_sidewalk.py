from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSidewalk(str, Enum):
    """The wireless device type."""

    SIDEWALK = "Sidewalk"
    LO_RA_WAN = "LoRaWAN"

    __str__ = str.__str__


TypeSidewalkOrStr: TypeAlias = Annotated[TypeSidewalk | str, open_enum_validator(TypeSidewalk)]
