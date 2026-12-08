from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gsm_local_id import GsmLocalId, GsmLocalIdDict
from .gsm_nmr_obj import GsmNmrObj, GsmNmrObjDict


class GsmObj(SdkBaseModel):
    mcc: int = Field(alias="Mcc")
    """Mobile Country Code."""

    mnc: int = Field(alias="Mnc")
    """Mobile Network Code."""

    lac: int = Field(alias="Lac")
    """Location area code."""

    geran_cid: int = Field(alias="GeranCid")
    """GERAN (GSM EDGE Radio Access Network) Cell Global Identifier."""

    gsm_local_id: Optional[GsmLocalId] = Field(default=UNSET, alias="GsmLocalId")
    gsm_timing_advance: Optional[int] = Field(default=UNSET, alias="GsmTimingAdvance")
    """Timing advance value, which corresponds to the length of time a signal takes to reach the base station from a
    mobile phone."""

    rx_level: Optional[int] = Field(default=UNSET, alias="RxLevel")
    """Rx level, which is the received signal power, measured in dBm (decibel-milliwatts)."""

    gsm_nmr: Optional[list[GsmNmrObj]] = Field(default=UNSET, alias="GsmNmr")
    """GSM object for network measurement reports."""


class GsmObjDict(TypedDict):
    mcc: int
    mnc: int
    lac: int
    geran_cid: int
    gsm_local_id: NotRequired[GsmLocalIdDict]
    gsm_timing_advance: NotRequired[int]
    rx_level: NotRequired[int]
    gsm_nmr: NotRequired[list[GsmNmrObjDict]]
