from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WiFiAccessPoint(SdkBaseModel):
    mac_address: str = Field(alias="MacAddress")
    """Wi-Fi MAC Address."""

    rss: int = Field(alias="Rss")
    """Received signal strength (dBm) of the WLAN measurement data."""


class WiFiAccessPointDict(TypedDict):
    mac_address: str
    rss: int
