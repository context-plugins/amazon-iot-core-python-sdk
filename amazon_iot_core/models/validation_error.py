from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidationError(SdkBaseModel):
    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The description of an error found in the behaviors."""


class ValidationErrorDict(TypedDict):
    error_message: NotRequired[str]
