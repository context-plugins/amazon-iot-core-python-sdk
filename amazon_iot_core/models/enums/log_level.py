from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevel(str, Enum):
    """Specifies the type of information to be logged."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelOrStr: TypeAlias = Annotated[LogLevel | str, open_enum_validator(LogLevel)]
