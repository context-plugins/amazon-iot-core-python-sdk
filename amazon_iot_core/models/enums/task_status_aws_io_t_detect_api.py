from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskStatusAwsIoTDetectApi(str, Enum):
    """The status of the task."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


TaskStatusAwsIoTDetectApiOrStr: TypeAlias = Annotated[
    TaskStatusAwsIoTDetectApi | str, open_enum_validator(TaskStatusAwsIoTDetectApi)
]
