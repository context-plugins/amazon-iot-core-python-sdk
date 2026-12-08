from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultLogLevelAwsIoTOperationsApi(str, Enum):
    """The default log level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DefaultLogLevelAwsIoTOperationsApiOrStr: TypeAlias = Annotated[
    DefaultLogLevelAwsIoTOperationsApi | str, open_enum_validator(DefaultLogLevelAwsIoTOperationsApi)
]
