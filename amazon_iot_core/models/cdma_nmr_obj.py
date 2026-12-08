from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CdmaNmrObj(SdkBaseModel):
    pn_offset: int = Field(alias="PnOffset")
    """Pseudo-noise offset, which is a characteristic of the signal from a cell on a radio tower."""

    cdma_channel: int = Field(alias="CdmaChannel")
    """CDMA channel information."""

    pilot_power: Optional[int] = Field(default=UNSET, alias="PilotPower")
    """Transmit power level of the pilot signal, measured in dBm (decibel-milliwatts)."""

    base_station_id: Optional[int] = Field(default=UNSET, alias="BaseStationId")
    """CDMA base station ID (BSID)."""


class CdmaNmrObjDict(TypedDict):
    pn_offset: int
    cdma_channel: int
    pilot_power: NotRequired[int]
    base_station_id: NotRequired[int]
