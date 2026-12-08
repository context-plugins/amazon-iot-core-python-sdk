from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskStatusDescribeAuditMitigationActionsTaskResponse(str, Enum):
    """The current status of the task."""

    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


TaskStatusDescribeAuditMitigationActionsTaskResponseOrStr: TypeAlias = Annotated[
    TaskStatusDescribeAuditMitigationActionsTaskResponse | str,
    open_enum_validator(TaskStatusDescribeAuditMitigationActionsTaskResponse),
]
