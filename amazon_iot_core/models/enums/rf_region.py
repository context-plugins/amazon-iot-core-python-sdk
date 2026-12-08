from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RfRegion(str, Enum):
    EU868 = "EU868"
    US915 = "US915"
    AU915 = "AU915"
    AS923_1 = "AS923-1"
    AS923_2 = "AS923-2"
    AS923_3 = "AS923-3"
    AS923_4 = "AS923-4"
    EU433 = "EU433"
    CN470 = "CN470"
    CN779 = "CN779"
    RU864 = "RU864"
    KR920 = "KR920"
    IN865 = "IN865"

    __str__ = str.__str__


RfRegionOrStr: TypeAlias = Annotated[RfRegion | str, open_enum_validator(RfRegion)]
