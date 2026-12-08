from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .api_tunneling_iot_tag import ApiTunnelingIotTag, ApiTunnelingIotTagDict
from .api_tunneling_iot_timeout_config import ApiTunnelingIotTimeoutConfig, ApiTunnelingIotTimeoutConfigDict
from .connection_state import ConnectionState, ConnectionStateDict
from .destination_config import DestinationConfig, DestinationConfigDict
from .enums.status_open import StatusOpenOrStr


class Tunnel(SdkBaseModel):
    tunnel_id: Optional[str] = Field(default=UNSET, alias="tunnelId")
    """A unique alpha-numeric ID that identifies a tunnel."""

    tunnel_arn: Optional[str] = Field(default=UNSET, alias="tunnelArn")
    """The Amazon Resource Name (ARN) of a tunnel."""

    status: Optional[StatusOpenOrStr] = UNSET
    """The status of a tunnel. Valid values are: Open and Closed."""

    source_connection_state: Optional[ConnectionState] = Field(default=UNSET, alias="sourceConnectionState")
    destination_connection_state: Optional[ConnectionState] = Field(default=UNSET, alias="destinationConnectionState")
    description: Optional[str] = UNSET
    """A description of the tunnel."""

    destination_config: Optional[DestinationConfig] = Field(default=UNSET, alias="destinationConfig")
    timeout_config: Optional[ApiTunnelingIotTimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")
    tags: Optional[list[ApiTunnelingIotTag]] = UNSET
    """A list of tag metadata associated with the secure tunnel."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time when the tunnel was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The last time the tunnel was updated."""


class TunnelDict(TypedDict):
    tunnel_id: NotRequired[str]
    tunnel_arn: NotRequired[str]
    status: NotRequired[StatusOpenOrStr]
    source_connection_state: NotRequired[ConnectionStateDict]
    destination_connection_state: NotRequired[ConnectionStateDict]
    description: NotRequired[str]
    destination_config: NotRequired[DestinationConfigDict]
    timeout_config: NotRequired[ApiTunnelingIotTimeoutConfigDict]
    tags: NotRequired[list[ApiTunnelingIotTagDict]]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
