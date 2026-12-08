from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Beaconing(SdkBaseModel):
    data_rate: Optional[int] = Field(default=UNSET, alias="DataRate")
    """The data rate for gateways that are sending the beacons."""

    frequencies: Optional[list[int]] = Field(default=UNSET, alias="Frequencies")
    """The frequency list for the gateways to send the beacons."""


class BeaconingDict(TypedDict):
    data_rate: NotRequired[int]
    frequencies: NotRequired[list[int]]
