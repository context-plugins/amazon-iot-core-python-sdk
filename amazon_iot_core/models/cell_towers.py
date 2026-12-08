from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cdma_obj import CdmaObj, CdmaObjDict
from .gsm_obj import GsmObj, GsmObjDict
from .lte_obj import LteObj, LteObjDict
from .tdscdma_obj import TdscdmaObj, TdscdmaObjDict
from .wcdma_obj import WcdmaObj, WcdmaObjDict


class CellTowers(SdkBaseModel):
    gsm: Optional[list[GsmObj]] = Field(default=UNSET, alias="Gsm")
    """GSM object information."""

    wcdma: Optional[list[WcdmaObj]] = Field(default=UNSET, alias="Wcdma")
    """WCDMA object information."""

    tdscdma: Optional[list[TdscdmaObj]] = Field(default=UNSET, alias="Tdscdma")
    """TD-SCDMA object information."""

    lte: Optional[list[LteObj]] = Field(default=UNSET, alias="Lte")
    """LTE object information."""

    cdma: Optional[list[CdmaObj]] = Field(default=UNSET, alias="Cdma")
    """CDMA object information."""


class CellTowersDict(TypedDict):
    gsm: NotRequired[list[GsmObjDict]]
    wcdma: NotRequired[list[WcdmaObjDict]]
    tdscdma: NotRequired[list[TdscdmaObjDict]]
    lte: NotRequired[list[LteObjDict]]
    cdma: NotRequired[list[CdmaObjDict]]
