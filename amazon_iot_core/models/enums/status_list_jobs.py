from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListJobs(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    CANCELED = "CANCELED"
    COMPLETED = "COMPLETED"
    DELETION_IN_PROGRESS = "DELETION_IN_PROGRESS"
    SCHEDULED = "SCHEDULED"

    __str__ = str.__str__


StatusListJobsOrStr: TypeAlias = Annotated[StatusListJobs | str, open_enum_validator(StatusListJobs)]
