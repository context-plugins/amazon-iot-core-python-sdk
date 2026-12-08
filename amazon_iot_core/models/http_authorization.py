from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sig_v4_authorization import SigV4Authorization, SigV4AuthorizationDict


class HttpAuthorization(SdkBaseModel):
    sigv4: Optional[SigV4Authorization] = UNSET


class HttpAuthorizationDict(TypedDict):
    sigv4: NotRequired[SigV4AuthorizationDict]
