from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CertificateValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Additional information about the exception."""


class CertificateValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
