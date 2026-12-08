from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LteNmrObj(SdkBaseModel):
    pci: int = Field(alias="Pci")
    """Physical cell ID."""

    earfcn: int = Field(alias="Earfcn")
    """E-UTRA (Evolved universal terrestrial Radio Access) absolute radio frequency channel Number (EARFCN)."""

    eutran_cid: Optional[int] = Field(default=UNSET, alias="EutranCid")
    """E-UTRAN (Evolved Universal Terrestrial Radio Access Network) cell global identifier (EUTRANCID)."""

    rsrp: Optional[int] = Field(default=UNSET, alias="Rsrp")
    """Signal power of the reference signal received, measured in dBm (decibel-milliwatts)."""

    rsrq: Optional[float] = Field(default=UNSET, alias="Rsrq")
    """Signal quality of the reference Signal received, measured in decibels (dB)."""


class LteNmrObjDict(TypedDict):
    pci: int
    earfcn: int
    eutran_cid: NotRequired[int]
    rsrp: NotRequired[int]
    rsrq: NotRequired[float]
