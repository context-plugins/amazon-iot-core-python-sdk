from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataAtsIotConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message for the exception."""


class DataAtsIotConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
