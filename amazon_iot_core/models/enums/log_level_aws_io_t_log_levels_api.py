from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LogLevelAwsIoTLogLevelsApi(str, Enum):
    INFO = "INFO"
    ERROR = "ERROR"
    DISABLED = "DISABLED"

    __str__ = str.__str__


LogLevelAwsIoTLogLevelsApiOrStr: TypeAlias = Annotated[
    LogLevelAwsIoTLogLevelsApi | str, open_enum_validator(LogLevelAwsIoTLogLevelsApi)
]
