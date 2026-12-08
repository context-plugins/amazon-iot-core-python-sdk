from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorInfo(SdkBaseModel):
    code: Optional[str] = UNSET
    """The error code."""

    message: Optional[str] = UNSET
    """The error message."""


class ErrorInfoDict(TypedDict):
    code: NotRequired[str]
    message: NotRequired[str]
