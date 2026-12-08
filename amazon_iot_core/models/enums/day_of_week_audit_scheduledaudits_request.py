from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayOfWeekAuditScheduledauditsRequest(str, Enum):
    """The day of the week on which the scheduled audit takes place, either SUN, MON, TUE, WED, THU, FRI, or SAT. This
    field is required if the frequency parameter is set to WEEKLY or BIWEEKLY."""

    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"

    __str__ = str.__str__


DayOfWeekAuditScheduledauditsRequestOrStr: TypeAlias = Annotated[
    DayOfWeekAuditScheduledauditsRequest | str, open_enum_validator(DayOfWeekAuditScheduledauditsRequest)
]
