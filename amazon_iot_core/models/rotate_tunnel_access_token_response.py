from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RotateTunnelAccessTokenResponse(SdkBaseModel):
    tunnel_arn: Optional[str] = Field(default=UNSET, alias="tunnelArn")
    """The Amazon Resource Name for the tunnel."""

    source_access_token: Optional[str] = Field(default=UNSET, alias="sourceAccessToken")
    """The client access token that the source local proxy uses to connect to IoT Secure Tunneling."""

    destination_access_token: Optional[str] = Field(default=UNSET, alias="destinationAccessToken")
    """The client access token that the destination local proxy uses to connect to IoT Secure Tunneling."""


class RotateTunnelAccessTokenResponseDict(TypedDict):
    tunnel_arn: NotRequired[str]
    source_access_token: NotRequired[str]
    destination_access_token: NotRequired[str]
