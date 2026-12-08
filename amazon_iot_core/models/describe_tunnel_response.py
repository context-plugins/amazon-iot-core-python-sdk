from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tunnel import Tunnel, TunnelDict


class DescribeTunnelResponse(SdkBaseModel):
    tunnel: Optional[Tunnel] = UNSET


class DescribeTunnelResponseDict(TypedDict):
    tunnel: NotRequired[TunnelDict]
