from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskStatus(str, Enum):
    """The current state of the audit mitigation actions task."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


TaskStatusOrStr: TypeAlias = Annotated[TaskStatus | str, open_enum_validator(TaskStatus)]
