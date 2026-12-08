from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CheckRunStatus(str, Enum):
    """The completion status of this check. One of "IN_PROGRESS", "WAITING_FOR_DATA_COLLECTION", "CANCELED",
    "COMPLETED_COMPLIANT", "COMPLETED_NON_COMPLIANT", or "FAILED"."""

    IN_PROGRESS = "IN_PROGRESS"
    WAITING_FOR_DATA_COLLECTION = "WAITING_FOR_DATA_COLLECTION"
    CANCELED = "CANCELED"
    COMPLETED_COMPLIANT = "COMPLETED_COMPLIANT"
    COMPLETED_NON_COMPLIANT = "COMPLETED_NON_COMPLIANT"
    FAILED = "FAILED"

    __str__ = str.__str__


CheckRunStatusOrStr: TypeAlias = Annotated[CheckRunStatus | str, open_enum_validator(CheckRunStatus)]
