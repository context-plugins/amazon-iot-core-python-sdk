from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tdscdma_local_id import TdscdmaLocalId, TdscdmaLocalIdDict
from .tdscdma_nmr_obj import TdscdmaNmrObj, TdscdmaNmrObjDict


class TdscdmaObj(SdkBaseModel):
    mcc: int = Field(alias="Mcc")
    """Mobile Country Code."""

    mnc: int = Field(alias="Mnc")
    """Mobile Network Code."""

    lac: Optional[int] = Field(default=UNSET, alias="Lac")
    """Location Area Code."""

    utran_cid: int = Field(alias="UtranCid")
    """UTRAN (UMTS Terrestrial Radio Access Network) Cell Global Identifier."""

    tdscdma_local_id: Optional[TdscdmaLocalId] = Field(default=UNSET, alias="TdscdmaLocalId")
    tdscdma_timing_advance: Optional[int] = Field(default=UNSET, alias="TdscdmaTimingAdvance")
    """TD-SCDMA Timing advance."""

    rscp: Optional[int] = Field(default=UNSET, alias="Rscp")
    """Signal power of the received signal (Received Signal Code Power), measured in decibel-milliwatts (dBm)."""

    path_loss: Optional[int] = Field(default=UNSET, alias="PathLoss")
    """Path loss, or path attenuation, is the reduction in power density of an electromagnetic wave as it propagates
    through space."""

    tdscdma_nmr: Optional[list[TdscdmaNmrObj]] = Field(default=UNSET, alias="TdscdmaNmr")
    """TD-SCDMA object for network measurement reports."""


class TdscdmaObjDict(TypedDict):
    mcc: int
    mnc: int
    lac: NotRequired[int]
    utran_cid: int
    tdscdma_local_id: NotRequired[TdscdmaLocalIdDict]
    tdscdma_timing_advance: NotRequired[int]
    rscp: NotRequired[int]
    path_loss: NotRequired[int]
    tdscdma_nmr: NotRequired[list[TdscdmaNmrObjDict]]
