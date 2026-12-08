from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BatteryLevel(str, Enum):
    """Sidewalk device battery level."""

    NORMAL = "normal"
    LOW = "low"
    CRITICAL = "critical"

    __str__ = str.__str__


BatteryLevelOrStr: TypeAlias = Annotated[BatteryLevel | str, open_enum_validator(BatteryLevel)]
