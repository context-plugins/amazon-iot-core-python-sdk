from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayOfWeekScheduledAuditMetadata(str, Enum):
    """The day of the week on which the scheduled audit is run (if the frequency is "WEEKLY" or "BIWEEKLY")."""

    SUN = "SUN"
    MON = "MON"
    TUE = "TUE"
    WED = "WED"
    THU = "THU"
    FRI = "FRI"
    SAT = "SAT"

    __str__ = str.__str__


DayOfWeekScheduledAuditMetadataOrStr: TypeAlias = Annotated[
    DayOfWeekScheduledAuditMetadata | str, open_enum_validator(DayOfWeekScheduledAuditMetadata)
]
