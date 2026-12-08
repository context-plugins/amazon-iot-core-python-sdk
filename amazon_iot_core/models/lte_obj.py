from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lte_local_id import LteLocalId, LteLocalIdDict
from .lte_nmr_obj import LteNmrObj, LteNmrObjDict


class LteObj(SdkBaseModel):
    mcc: int = Field(alias="Mcc")
    """Mobile Country Code."""

    mnc: int = Field(alias="Mnc")
    """Mobile Network Code."""

    eutran_cid: int = Field(alias="EutranCid")
    """E-UTRAN (Evolved Universal Terrestrial Radio Access Network) Cell Global Identifier."""

    tac: Optional[int] = Field(default=UNSET, alias="Tac")
    """LTE tracking area code."""

    lte_local_id: Optional[LteLocalId] = Field(default=UNSET, alias="LteLocalId")
    lte_timing_advance: Optional[int] = Field(default=UNSET, alias="LteTimingAdvance")
    """LTE timing advance."""

    rsrp: Optional[int] = Field(default=UNSET, alias="Rsrp")
    """Signal power of the reference signal received, measured in dBm (decibel-milliwatts)."""

    rsrq: Optional[float] = Field(default=UNSET, alias="Rsrq")
    """Signal quality of the reference Signal received, measured in decibels (dB)."""

    nr_capable: Optional[bool] = Field(default=UNSET, alias="NrCapable")
    """Parameter that determines whether the LTE object is capable of supporting NR (new radio)."""

    lte_nmr: Optional[list[LteNmrObj]] = Field(default=UNSET, alias="LteNmr")
    """LTE object for network measurement reports."""


class LteObjDict(TypedDict):
    mcc: int
    mnc: int
    eutran_cid: int
    tac: NotRequired[int]
    lte_local_id: NotRequired[LteLocalIdDict]
    lte_timing_advance: NotRequired[int]
    rsrp: NotRequired[int]
    rsrq: NotRequired[float]
    nr_capable: NotRequired[bool]
    lte_nmr: NotRequired[list[LteNmrObjDict]]
