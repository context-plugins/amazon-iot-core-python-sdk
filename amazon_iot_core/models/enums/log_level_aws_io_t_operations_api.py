from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelAwsIoTOperationsApi(str, Enum):
    """The logging level for the specified event type. Determines the verbosity of log messages generated for this event
    type."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelAwsIoTOperationsApiOrStr: TypeAlias = Annotated[
    LogLevelAwsIoTOperationsApi | str, open_enum_validator(LogLevelAwsIoTOperationsApi)
]
