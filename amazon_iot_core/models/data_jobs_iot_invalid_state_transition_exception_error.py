from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataJobsIotInvalidStateTransitionExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class DataJobsIotInvalidStateTransitionExceptionErrorDict(TypedDict):
    message: NotRequired[str]
