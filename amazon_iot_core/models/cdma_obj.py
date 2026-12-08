from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cdma_local_id import CdmaLocalId, CdmaLocalIdDict
from .cdma_nmr_obj import CdmaNmrObj, CdmaNmrObjDict


class CdmaObj(SdkBaseModel):
    system_id: int = Field(alias="SystemId")
    """CDMA system ID (SID)."""

    network_id: int = Field(alias="NetworkId")
    """CDMA network ID (NID)."""

    base_station_id: int = Field(alias="BaseStationId")
    """CDMA base station ID (BSID)."""

    registration_zone: Optional[int] = Field(default=UNSET, alias="RegistrationZone")
    """CDMA registration zone (RZ)."""

    cdma_local_id: Optional[CdmaLocalId] = Field(default=UNSET, alias="CdmaLocalId")
    pilot_power: Optional[int] = Field(default=UNSET, alias="PilotPower")
    """Transmit power level of the pilot signal, measured in dBm (decibel-milliwatts)."""

    base_lat: Optional[float] = Field(default=UNSET, alias="BaseLat")
    """CDMA base station latitude in degrees."""

    base_lng: Optional[float] = Field(default=UNSET, alias="BaseLng")
    """CDMA base station longitude in degrees."""

    cdma_nmr: Optional[list[CdmaNmrObj]] = Field(default=UNSET, alias="CdmaNmr")
    """CDMA network measurement reports."""


class CdmaObjDict(TypedDict):
    system_id: int
    network_id: int
    base_station_id: int
    registration_zone: NotRequired[int]
    cdma_local_id: NotRequired[CdmaLocalIdDict]
    pilot_power: NotRequired[int]
    base_lat: NotRequired[float]
    base_lng: NotRequired[float]
    cdma_nmr: NotRequired[list[CdmaNmrObjDict]]
