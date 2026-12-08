from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LoRaWanGatewayVersion(SdkBaseModel):
    package_version: Optional[str] = Field(default=UNSET, alias="PackageVersion")
    """The version of the wireless gateway firmware."""

    model: Optional[str] = Field(default=UNSET, alias="Model")
    """The model number of the wireless gateway."""

    station: Optional[str] = Field(default=UNSET, alias="Station")
    """The basic station version of the wireless gateway."""


class LoRaWanGatewayVersionDict(TypedDict):
    package_version: NotRequired[str]
    model: NotRequired[str]
    station: NotRequired[str]
