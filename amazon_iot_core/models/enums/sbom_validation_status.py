from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SbomValidationStatus(str, Enum):
    """The status of the initial validation for the software bill of materials against the Software Package Data
    Exchange (SPDX) and CycloneDX industry standard formats."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


SbomValidationStatusOrStr: TypeAlias = Annotated[SbomValidationStatus | str, open_enum_validator(SbomValidationStatus)]
