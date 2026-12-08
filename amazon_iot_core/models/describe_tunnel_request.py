from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeTunnelRequest(SdkBaseModel):
    tunnel_id: str = Field(alias="tunnelId")
    """The tunnel to describe."""


class DescribeTunnelRequestDict(TypedDict):
    tunnel_id: str
