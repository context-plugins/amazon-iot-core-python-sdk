from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThingConnectivity(SdkBaseModel):
    connected: Optional[bool] = UNSET
    """True if the thing is connected to the Amazon Web Services IoT Core service; false if it is not connected."""

    timestamp: Optional[int] = UNSET
    """The epoch time (in milliseconds) when the thing last connected or disconnected."""

    disconnect_reason: Optional[str] = Field(default=UNSET, alias="disconnectReason")
    """The reason that the client is disconnected."""

    keep_alive_duration: Optional[int] = Field(default=UNSET, alias="keepAliveDuration")
    """The keep-alive interval in seconds that the client specified when establishing the connection."""

    clean_session: Optional[bool] = Field(default=UNSET, alias="cleanSession")
    """Indicates whether the client is using a clean session. Returns true for clean sessions."""

    session_expiry: Optional[int] = Field(default=UNSET, alias="sessionExpiry")
    """The session expiry interval in seconds for the MQTT client connection. This value indicates how long the session
    will remain active after the client disconnects."""

    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The unique identifier of the MQTT client."""


class ThingConnectivityDict(TypedDict):
    connected: NotRequired[bool]
    timestamp: NotRequired[int]
    disconnect_reason: NotRequired[str]
    keep_alive_duration: NotRequired[int]
    clean_session: NotRequired[bool]
    session_expiry: NotRequired[int]
    client_id: NotRequired[str]
