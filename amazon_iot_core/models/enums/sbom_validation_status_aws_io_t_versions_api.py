from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SbomValidationStatusAwsIoTVersionsApi(str, Enum):
    """The status of the validation for a new software bill of materials added to a software package version."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


SbomValidationStatusAwsIoTVersionsApiOrStr: TypeAlias = Annotated[
    SbomValidationStatusAwsIoTVersionsApi | str, open_enum_validator(SbomValidationStatusAwsIoTVersionsApi)
]
