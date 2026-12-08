from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloseTunnelRequest(SdkBaseModel):
    tunnel_id: str = Field(alias="tunnelId")
    """The ID of the tunnel to close."""

    delete: Optional[bool] = UNSET
    """When set to true, IoT Secure Tunneling deletes the tunnel data immediately."""


class CloseTunnelRequestDict(TypedDict):
    tunnel_id: str
    delete: NotRequired[bool]
