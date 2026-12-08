from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCommandExecutionsRequest(str, Enum):
    """List all command executions for the device that have a particular status. For example, you can filter the list to
    display only command executions that have failed or timed out."""

    CREATED = "CREATED"
    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"
    REJECTED = "REJECTED"
    TIMED_OUT = "TIMED_OUT"

    __str__ = str.__str__


StatusCommandExecutionsRequestOrStr: TypeAlias = Annotated[
    StatusCommandExecutionsRequest | str, open_enum_validator(StatusCommandExecutionsRequest)
]
