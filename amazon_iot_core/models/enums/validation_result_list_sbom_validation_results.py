from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationResultListSbomValidationResults(str, Enum):
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


ValidationResultListSbomValidationResultsOrStr: TypeAlias = Annotated[
    ValidationResultListSbomValidationResults | str, open_enum_validator(ValidationResultListSbomValidationResults)
]
