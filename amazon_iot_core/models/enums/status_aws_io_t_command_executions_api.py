from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTCommandExecutionsApi(str, Enum):
    """The status of the command executions."""

    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    REJECTED = "REJECTED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusAwsIoTCommandExecutionsApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTCommandExecutionsApi | str, open_enum_validator(StatusAwsIoTCommandExecutionsApi)
]
