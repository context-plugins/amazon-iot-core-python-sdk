from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotdeviceadvisorValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Sends a Validation Exception message."""


class ApiIotdeviceadvisorValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
