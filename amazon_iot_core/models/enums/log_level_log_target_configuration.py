from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelLogTargetConfiguration(str, Enum):
    """The logging level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelLogTargetConfigurationOrStr: TypeAlias = Annotated[
    LogLevelLogTargetConfiguration | str, open_enum_validator(LogLevelLogTargetConfiguration)
]
