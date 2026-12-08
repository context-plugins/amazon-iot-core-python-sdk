from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DestinationConfig(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the IoT thing to which you want to connect."""

    services: list[str]
    """A list of service names that identify the target application. The IoT client running on the destination device
    reads this value and uses it to look up a port or an IP address and a port. The IoT client instantiates the local
    proxy, which uses this information to connect to the destination application."""


class DestinationConfigDict(TypedDict):
    thing_name: NotRequired[str]
    services: list[str]
