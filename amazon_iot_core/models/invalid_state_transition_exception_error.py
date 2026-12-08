from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvalidStateTransitionExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message for the exception."""


class InvalidStateTransitionExceptionErrorDict(TypedDict):
    message: NotRequired[str]
