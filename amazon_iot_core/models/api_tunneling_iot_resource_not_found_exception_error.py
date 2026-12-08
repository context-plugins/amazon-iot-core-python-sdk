from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiTunnelingIotResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET


class ApiTunnelingIotResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
