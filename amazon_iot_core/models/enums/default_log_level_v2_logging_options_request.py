from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultLogLevelV2LoggingOptionsRequest(str, Enum):
    """The default logging level."""

    DEBUG = "DEBUG"
    INFO = "INFO"
    ERROR = "ERROR"
    WARN = "WARN"
    DISABLED = "DISABLED"

    __str__ = str.__str__


DefaultLogLevelV2LoggingOptionsRequestOrStr: TypeAlias = Annotated[
    DefaultLogLevelV2LoggingOptionsRequest | str, open_enum_validator(DefaultLogLevelV2LoggingOptionsRequest)
]
