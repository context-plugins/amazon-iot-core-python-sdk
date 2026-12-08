from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ForbiddenExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ForbiddenExceptionErrorDict(TypedDict):
    message: NotRequired[str]
