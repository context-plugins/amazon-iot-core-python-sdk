from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalFailureExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message for the exception."""


class InternalFailureExceptionErrorDict(TypedDict):
    message: NotRequired[str]
