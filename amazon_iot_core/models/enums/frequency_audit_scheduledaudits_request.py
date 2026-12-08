from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FrequencyAuditScheduledauditsRequest(str, Enum):
    """How often the scheduled audit takes place, either DAILY, WEEKLY, BIWEEKLY or MONTHLY. The start time of each
    audit is determined by the system."""

    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    BIWEEKLY = "BIWEEKLY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


FrequencyAuditScheduledauditsRequestOrStr: TypeAlias = Annotated[
    FrequencyAuditScheduledauditsRequest | str, open_enum_validator(FrequencyAuditScheduledauditsRequest)
]
