from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_tunneling_iot_tag import ApiTunnelingIotTag, ApiTunnelingIotTagDict
from .api_tunneling_iot_timeout_config import ApiTunnelingIotTimeoutConfig, ApiTunnelingIotTimeoutConfigDict
from .destination_config import DestinationConfig, DestinationConfigDict


class OpenTunnelRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    """A short text description of the tunnel."""

    tags: Optional[list[ApiTunnelingIotTag]] = UNSET
    """A collection of tag metadata."""

    destination_config: Optional[DestinationConfig] = Field(default=UNSET, alias="destinationConfig")
    timeout_config: Optional[ApiTunnelingIotTimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")


class OpenTunnelRequestDict(TypedDict):
    description: NotRequired[str]
    tags: NotRequired[list[ApiTunnelingIotTagDict]]
    destination_config: NotRequired[DestinationConfigDict]
    timeout_config: NotRequired[ApiTunnelingIotTimeoutConfigDict]
