from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .http_context import HttpContext, HttpContextDict
from .mqtt_context import MqttContext, MqttContextDict
from .tls_context import TlsContext, TlsContextDict


class AuthorizerTestRequest(SdkBaseModel):
    token: Optional[str] = UNSET
    """The token returned by your custom authentication service."""

    token_signature: Optional[str] = Field(default=UNSET, alias="tokenSignature")
    """The signature made with the token and your custom authentication service's private key. This value must be
    Base-64-encoded."""

    http_context: Optional[HttpContext] = Field(default=UNSET, alias="httpContext")
    mqtt_context: Optional[MqttContext] = Field(default=UNSET, alias="mqttContext")
    tls_context: Optional[TlsContext] = Field(default=UNSET, alias="tlsContext")


class AuthorizerTestRequestDict(TypedDict):
    token: NotRequired[str]
    token_signature: NotRequired[str]
    http_context: NotRequired[HttpContextDict]
    mqtt_context: NotRequired[MqttContextDict]
    tls_context: NotRequired[TlsContextDict]
