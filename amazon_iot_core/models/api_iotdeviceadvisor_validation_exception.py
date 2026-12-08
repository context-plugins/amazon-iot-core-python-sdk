from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotdeviceadvisorValidationException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Sends a Validation Exception message."""


class ApiIotdeviceadvisorValidationExceptionDict(TypedDict):
    message: NotRequired[str]
