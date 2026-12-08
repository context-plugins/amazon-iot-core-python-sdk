from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotdeviceadvisorResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Sends a Resource Not Found Exception message."""


class ApiIotdeviceadvisorResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
