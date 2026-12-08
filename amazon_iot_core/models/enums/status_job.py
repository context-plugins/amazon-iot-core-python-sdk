from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusJob(str, Enum):
    """The status of the job, one of IN_PROGRESS, CANCELED, DELETION_IN_PROGRESS or COMPLETED."""

    IN_PROGRESS = "IN_PROGRESS"
    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    DELETION_IN_PROGRESS = "DELETION_IN_PROGRESS"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


StatusJobOrStr: TypeAlias = Annotated[StatusJob | str, open_enum_validator(StatusJob)]
