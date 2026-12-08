from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MqttContext(SdkBaseModel):
    username: Optional[str] = UNSET
    """The value of the username key in an MQTT authorization request."""

    password: Optional[str] = UNSET
    """The value of the password key in an MQTT authorization request."""

    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The value of the clientId key in an MQTT authorization request."""


class MqttContextDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    client_id: NotRequired[str]
