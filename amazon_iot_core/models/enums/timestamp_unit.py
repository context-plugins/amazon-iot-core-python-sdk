from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimestampUnit(str, Enum):
    """The precision of the timestamp written with each data point. Valid values are s (seconds), ms (milliseconds), us
    (microseconds), and ns (nanoseconds). If omitted, the topic rule action uses ms."""

    S = "s"
    MS = "ms"
    US = "us"
    NS = "ns"

    __str__ = str.__str__


TimestampUnitOrStr: TypeAlias = Annotated[TimestampUnit | str, open_enum_validator(TimestampUnit)]
