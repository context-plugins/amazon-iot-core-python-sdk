from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataJobsIotThrottlingException(SdkBaseModel):
    message: Optional[str] = UNSET
    """The message associated with the exception."""

    payload: Optional[str] = UNSET
    """The payload associated with the exception."""


class DataJobsIotThrottlingExceptionDict(TypedDict):
    message: NotRequired[str]
    payload: NotRequired[str]
