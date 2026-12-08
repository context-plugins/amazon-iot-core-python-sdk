from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelAwsIoTLoggingOptionsApi(str, Enum):
    """The logging level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelAwsIoTLoggingOptionsApiOrStr: TypeAlias = Annotated[
    LogLevelAwsIoTLoggingOptionsApi | str, open_enum_validator(LogLevelAwsIoTLoggingOptionsApi)
]
