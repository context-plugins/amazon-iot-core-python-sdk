from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr
from .enums.validation_result import ValidationResultOrStr


class SbomValidationResultSummary(SdkBaseModel):
    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    """The name of the SBOM file."""

    validation_result: Optional[ValidationResultOrStr] = Field(default=UNSET, alias="validationResult")
    """The end result of the SBOM validation."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="errorCode")
    """The errorCode representing the validation failure error if the SBOM validation failed."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The errorMessage representing the validation failure error if the SBOM validation failed."""


class SbomValidationResultSummaryDict(TypedDict):
    file_name: NotRequired[str]
    validation_result: NotRequired[ValidationResultOrStr]
    error_code: NotRequired[ErrorCodeOrStr]
    error_message: NotRequired[str]
