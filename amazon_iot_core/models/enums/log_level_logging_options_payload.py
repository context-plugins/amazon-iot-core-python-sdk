from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelLoggingOptionsPayload(str, Enum):
    """The log level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelLoggingOptionsPayloadOrStr: TypeAlias = Annotated[
    LogLevelLoggingOptionsPayload | str, open_enum_validator(LogLevelLoggingOptionsPayload)
]
