from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelV2LoggingLevelRequest(str, Enum):
    """The log level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelV2LoggingLevelRequestOrStr: TypeAlias = Annotated[
    LogLevelV2LoggingLevelRequest | str, open_enum_validator(LogLevelV2LoggingLevelRequest)
]
