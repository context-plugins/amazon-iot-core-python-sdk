from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotdeviceadvisorInternalServerException(SdkBaseModel):
    message: Optional[str] = UNSET
    """Sends an Internal Failure Exception message."""


class ApiIotdeviceadvisorInternalServerExceptionDict(TypedDict):
    message: NotRequired[str]
