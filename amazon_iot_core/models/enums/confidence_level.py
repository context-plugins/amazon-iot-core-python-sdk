from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfidenceLevel(str, Enum):
    """The sensitivity of anomalous behavior evaluation. Can be Low, Medium, or High."""

    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


ConfidenceLevelOrStr: TypeAlias = Annotated[ConfidenceLevel | str, open_enum_validator(ConfidenceLevel)]
