from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskType(str, Enum):
    """The type of this audit. One of "ON_DEMAND_AUDIT_TASK" or "SCHEDULED_AUDIT_TASK"."""

    ON_DEMAND_AUDIT_TASK = "ON_DEMAND_AUDIT_TASK"
    SCHEDULED_AUDIT_TASK = "SCHEDULED_AUDIT_TASK"

    __str__ = str.__str__


TaskTypeOrStr: TypeAlias = Annotated[TaskType | str, open_enum_validator(TaskType)]
