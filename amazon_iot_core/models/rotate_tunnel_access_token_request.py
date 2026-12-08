from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_config import DestinationConfig, DestinationConfigDict
from .enums.client_mode import ClientModeOrStr


class RotateTunnelAccessTokenRequest(SdkBaseModel):
    tunnel_id: str = Field(alias="tunnelId")
    """The tunnel for which you want to rotate the access tokens."""

    client_mode: ClientModeOrStr = Field(alias="clientMode")
    """The mode of the client that will use the client token, which can be either the source or destination, or both
    source and destination."""

    destination_config: Optional[DestinationConfig] = Field(default=UNSET, alias="destinationConfig")


class RotateTunnelAccessTokenRequestDict(TypedDict):
    tunnel_id: str
    client_mode: ClientModeOrStr
    destination_config: NotRequired[DestinationConfigDict]
