from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultLogLevel(str, Enum):
    INFO = "INFO"
    ERROR = "ERROR"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DefaultLogLevelOrStr: TypeAlias = Annotated[DefaultLogLevel | str, open_enum_validator(DefaultLogLevel)]
