from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Ip(SdkBaseModel):
    ip_address: str = Field(alias="IpAddress")
    """IP address information."""


class IpDict(TypedDict):
    ip_address: str
