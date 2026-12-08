from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VersionConflictExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message for the exception."""


class VersionConflictExceptionErrorDict(TypedDict):
    message: NotRequired[str]
