from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataJobsIotInvalidStateTransitionException(SdkBaseModel):
    message: Optional[str] = UNSET


class DataJobsIotInvalidStateTransitionExceptionDict(TypedDict):
    message: NotRequired[str]
