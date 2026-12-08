from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ForbiddenException(SdkBaseModel):
    message: Optional[str] = UNSET


class ForbiddenExceptionDict(TypedDict):
    message: NotRequired[str]
