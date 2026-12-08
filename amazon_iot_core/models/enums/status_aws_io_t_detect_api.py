from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTDetectApi(str, Enum):
    """The status of a mitigation action."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCESSFUL = "SUCCESSFUL"
    FAILED = "FAILED"
    SKIPPED = "SKIPPED"

    __str__ = str.__str__


StatusAwsIoTDetectApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTDetectApi | str, open_enum_validator(StatusAwsIoTDetectApi)
]
