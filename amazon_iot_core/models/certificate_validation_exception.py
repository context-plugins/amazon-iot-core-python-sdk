from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CertificateValidationException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Additional information about the exception."""


class CertificateValidationExceptionDict(TypedDict):
    message: NotRequired[str]
