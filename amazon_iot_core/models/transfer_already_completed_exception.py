from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransferAlreadyCompletedException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message for the exception."""


class TransferAlreadyCompletedExceptionDict(TypedDict):
    message: NotRequired[str]
