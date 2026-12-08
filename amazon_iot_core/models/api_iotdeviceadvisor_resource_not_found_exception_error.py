from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotdeviceadvisorResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Sends a Resource Not Found Exception message."""


class ApiIotdeviceadvisorResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
