from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTTasksApi(str, Enum):
    """The status of the request."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    FIRST_RETRY = "FIRST_RETRY"
    SECOND_RETRY = "SECOND_RETRY"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAwsIoTTasksApiOrStr: TypeAlias = Annotated[StatusAwsIoTTasksApi | str, open_enum_validator(StatusAwsIoTTasksApi)]
