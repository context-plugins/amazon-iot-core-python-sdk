from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotdeviceadvisorInternalServerExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Sends an Internal Failure Exception message."""


class ApiIotdeviceadvisorInternalServerExceptionErrorDict(TypedDict):
    message: NotRequired[str]
