from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.disconnect_reason import DisconnectReasonOrStr


class GetThingConnectivityDataResponse(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of your IoT thing."""

    connected: Optional[bool] = UNSET
    """A Boolean that indicates the connectivity status."""

    timestamp: Optional[RFC3339DateTime] = UNSET
    """The timestamp of when the device connected or disconnected."""

    disconnect_reason: Optional[DisconnectReasonOrStr] = Field(default=UNSET, alias="disconnectReason")
    """The reason that the client is disconnected."""

    source_ip: Optional[str] = Field(default=UNSET, alias="sourceIp")
    """The IP address of the client that initiated the connection."""

    source_port: Optional[int] = Field(default=UNSET, alias="sourcePort")
    """The client's source port."""

    target_ip: Optional[str] = Field(default=UNSET, alias="targetIp")
    """The IP address of the Amazon Web Services IoT Core endpoint that the client connected to."""

    target_port: Optional[int] = Field(default=UNSET, alias="targetPort")
    """The port number of the Amazon Web Services IoT Core endpoint that the client connected to."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="vpcEndpointId")
    """The ID of the VPC endpoint. Present for clients connected to Amazon Web Services IoT Core via a VPC endpoint."""

    keep_alive_duration: Optional[int] = Field(default=UNSET, alias="keepAliveDuration")
    """The keep-alive interval in seconds that the client specified when establishing the connection."""

    clean_session: Optional[bool] = Field(default=UNSET, alias="cleanSession")
    """Indicates whether the client is using a clean session. Returns true for clean sessions."""

    session_expiry: Optional[int] = Field(default=UNSET, alias="sessionExpiry")
    """The session expiry interval in seconds for the MQTT client connection. This value indicates how long the session
    will remain active after the client disconnects."""

    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The unique identifier of the MQTT client."""


class GetThingConnectivityDataResponseDict(TypedDict):
    thing_name: NotRequired[str]
    connected: NotRequired[bool]
    timestamp: NotRequired[RFC3339DateTime]
    disconnect_reason: NotRequired[DisconnectReasonOrStr]
    source_ip: NotRequired[str]
    source_port: NotRequired[int]
    target_ip: NotRequired[str]
    target_port: NotRequired[int]
    vpc_endpoint_id: NotRequired[str]
    keep_alive_duration: NotRequired[int]
    clean_session: NotRequired[bool]
    session_expiry: NotRequired[int]
    client_id: NotRequired[str]
