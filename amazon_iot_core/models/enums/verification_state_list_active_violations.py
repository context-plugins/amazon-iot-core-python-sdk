from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VerificationStateListActiveViolations(str, Enum):
    FALSE_POSITIVE = "FALSE_POSITIVE"
    BENIGN_POSITIVE = "BENIGN_POSITIVE"
    TRUE_POSITIVE = "TRUE_POSITIVE"
    UNKNOWN = "UNKNOWN"

    __str__ = str.__str__


VerificationStateListActiveViolationsOrStr: TypeAlias = Annotated[
    VerificationStateListActiveViolations | str, open_enum_validator(VerificationStateListActiveViolations)
]
