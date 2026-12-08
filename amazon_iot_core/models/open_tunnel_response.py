from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OpenTunnelResponse(SdkBaseModel):
    tunnel_id: Optional[str] = Field(default=UNSET, alias="tunnelId")
    """A unique alpha-numeric tunnel ID."""

    tunnel_arn: Optional[str] = Field(default=UNSET, alias="tunnelArn")
    """The Amazon Resource Name for the tunnel."""

    source_access_token: Optional[str] = Field(default=UNSET, alias="sourceAccessToken")
    """The access token the source local proxy uses to connect to IoT Secure Tunneling."""

    destination_access_token: Optional[str] = Field(default=UNSET, alias="destinationAccessToken")
    """The access token the destination local proxy uses to connect to IoT Secure Tunneling."""


class OpenTunnelResponseDict(TypedDict):
    tunnel_id: NotRequired[str]
    tunnel_arn: NotRequired[str]
    source_access_token: NotRequired[str]
    destination_access_token: NotRequired[str]
