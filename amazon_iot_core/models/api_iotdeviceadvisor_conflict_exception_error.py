from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotdeviceadvisorConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """Sends a Conflict Exception message."""


class ApiIotdeviceadvisorConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
