from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VersionsLimitExceededException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message for the exception."""


class VersionsLimitExceededExceptionDict(TypedDict):
    message: NotRequired[str]
