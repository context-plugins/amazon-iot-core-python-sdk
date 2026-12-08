from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Order(str, Enum):
    """The order of the geolocation target field. This field is optional. The default value is LatLon."""

    LAT_LON = "LatLon"
    LON_LAT = "LonLat"

    __str__ = str.__str__


OrderOrStr: TypeAlias = Annotated[Order | str, open_enum_validator(Order)]
