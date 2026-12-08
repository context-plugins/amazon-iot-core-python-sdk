from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayOfWeek(str, Enum):
    """The day of the week on which the scheduled audit takes place, either one of SUN, MON, TUE, WED, THU, FRI, or
    SAT."""

    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"

    __str__ = str.__str__


DayOfWeekOrStr: TypeAlias = Annotated[DayOfWeek | str, open_enum_validator(DayOfWeek)]
