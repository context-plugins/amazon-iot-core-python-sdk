from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiTunnelingIotResourceNotFoundException(SdkBaseModel):
    message: Optional[str] = UNSET


class ApiTunnelingIotResourceNotFoundExceptionDict(TypedDict):
    message: NotRequired[str]
