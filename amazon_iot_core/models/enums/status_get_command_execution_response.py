from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetCommandExecutionResponse(str, Enum):
    """The status of the command execution. After your devices receive the command and start performing the operations
    specified in the command, it can use the UpdateCommandExecution MQTT API to update the status information."""

    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    REJECTED = "REJECTED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusGetCommandExecutionResponseOrStr: TypeAlias = Annotated[
    StatusGetCommandExecutionResponse | str, open_enum_validator(StatusGetCommandExecutionResponse)
]
