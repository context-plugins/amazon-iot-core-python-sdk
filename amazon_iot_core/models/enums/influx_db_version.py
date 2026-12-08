from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InfluxDbVersion(str, Enum):
    """The major version of the InfluxDB instance. Valid values are V2 and V3."""

    V2 = "V2"
    V3 = "V3"

    __str__ = str.__str__


InfluxDbVersionOrStr: TypeAlias = Annotated[InfluxDbVersion | str, open_enum_validator(InfluxDbVersion)]
