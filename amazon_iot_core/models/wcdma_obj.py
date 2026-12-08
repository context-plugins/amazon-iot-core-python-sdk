from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wcdma_local_id import WcdmaLocalId, WcdmaLocalIdDict
from .wcdma_nmr_obj import WcdmaNmrObj, WcdmaNmrObjDict


class WcdmaObj(SdkBaseModel):
    mcc: int = Field(alias="Mcc")
    """Mobile Country Code."""

    mnc: int = Field(alias="Mnc")
    """Mobile Network Code."""

    lac: Optional[int] = Field(default=UNSET, alias="Lac")
    """Location Area Code."""

    utran_cid: int = Field(alias="UtranCid")
    """UTRAN (UMTS Terrestrial Radio Access Network) Cell Global Identifier."""

    wcdma_local_id: Optional[WcdmaLocalId] = Field(default=UNSET, alias="WcdmaLocalId")
    rscp: Optional[int] = Field(default=UNSET, alias="Rscp")
    """Received Signal Code Power (signal power) (dBm)."""

    path_loss: Optional[int] = Field(default=UNSET, alias="PathLoss")
    """Path loss, or path attenuation, is the reduction in power density of an electromagnetic wave as it propagates
    through space."""

    wcdma_nmr: Optional[list[WcdmaNmrObj]] = Field(default=UNSET, alias="WcdmaNmr")
    """WCDMA object for network measurement reports."""


class WcdmaObjDict(TypedDict):
    mcc: int
    mnc: int
    lac: NotRequired[int]
    utran_cid: int
    wcdma_local_id: NotRequired[WcdmaLocalIdDict]
    rscp: NotRequired[int]
    path_loss: NotRequired[int]
    wcdma_nmr: NotRequired[list[WcdmaNmrObjDict]]
