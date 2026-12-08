from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ValidationResult(str, Enum):
    """The end result of the SBOM validation."""

    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


ValidationResultOrStr: TypeAlias = Annotated[ValidationResult | str, open_enum_validator(ValidationResult)]
