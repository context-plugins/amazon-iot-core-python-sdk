from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetConnectionResponse(SdkBaseModel):
    connected: Optional[bool] = UNSET
    """The connection state of the client. Returns true if the client is currently connected, or false if the client is
    not connected."""

    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the thing associated with the principal of the MQTT client, if applicable."""

    clean_session: Optional[bool] = Field(default=UNSET, alias="cleanSession")
    """Indicates whether the client is using a clean session. Returns true for clean sessions or false for persistent
    sessions."""

    source_ip: Optional[str] = Field(default=UNSET, alias="sourceIp")
    """The IP address of the client that initiated the connection."""

    source_port: Optional[int] = Field(default=UNSET, alias="sourcePort")
    """The client's source port."""

    target_ip: Optional[str] = Field(default=UNSET, alias="targetIp")
    """The IP address of the Amazon Web Services IoT Core endpoint that the client connected to. For clients connected
    to VPC endpoints, this is the private IP address of the network interface the client is connected to."""

    target_port: Optional[int] = Field(default=UNSET, alias="targetPort")
    """The port number of the Amazon Web Services IoT Core endpoint that the client connected to."""

    keep_alive_duration: Optional[int] = Field(default=UNSET, alias="keepAliveDuration")
    """The keep-alive interval in seconds that the client specified when establishing the connection."""

    connected_since: Optional[int] = Field(default=UNSET, alias="connectedSince")
    """Unix timestamp (in milliseconds) indicating when the client connected. Present only when connected is true."""

    disconnected_since: Optional[int] = Field(default=UNSET, alias="disconnectedSince")
    """Unix timestamp (in milliseconds) indicating when the client disconnected. Present only when connected is false.
    This information is available for 30 minutes after the client disconnects."""

    disconnect_reason: Optional[str] = Field(default=UNSET, alias="disconnectReason")
    """The reason for the last disconnection, if the client is currently disconnected. See the developer guide for valid
    disconnect reasons."""

    session_expiry: Optional[int] = Field(default=UNSET, alias="sessionExpiry")
    """The session expiry interval in seconds for the MQTT client connection. This is configured by the user. This value
    indicates how long the session will remain active after the client disconnects."""

    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The unique identifier of the MQTT client. This is the same client ID that was used when the client established
    the connection."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="vpcEndpointId")
    """The ID of the VPC endpoint. Present for clients connected to IoT Core via a VPC endpoint."""


class GetConnectionResponseDict(TypedDict):
    connected: NotRequired[bool]
    thing_name: NotRequired[str]
    clean_session: NotRequired[bool]
    source_ip: NotRequired[str]
    source_port: NotRequired[int]
    target_ip: NotRequired[str]
    target_port: NotRequired[int]
    keep_alive_duration: NotRequired[int]
    connected_since: NotRequired[int]
    disconnected_since: NotRequired[int]
    disconnect_reason: NotRequired[str]
    session_expiry: NotRequired[int]
    client_id: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
