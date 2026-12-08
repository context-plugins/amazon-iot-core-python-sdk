from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FrequencyScheduledAuditMetadata(str, Enum):
    """How often the scheduled audit occurs."""

    DAILY = "DAILY"
    WEEKLY = "WEEKLY"
    BIWEEKLY = "BIWEEKLY"
    MONTHLY = "MONTHLY"

    __str__ = str.__str__


FrequencyScheduledAuditMetadataOrStr: TypeAlias = Annotated[
    FrequencyScheduledAuditMetadata | str, open_enum_validator(FrequencyScheduledAuditMetadata)
]
