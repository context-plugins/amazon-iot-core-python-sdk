from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WcdmaNmrObj(SdkBaseModel):
    uarfcndl: int = Field(alias="Uarfcndl")
    """WCDMA UTRA Absolute RF Channel Number downlink."""

    psc: int = Field(alias="Psc")
    """Primary Scrambling Code."""

    utran_cid: int = Field(alias="UtranCid")
    """UTRAN (UMTS Terrestrial Radio Access Network) Cell Global Identifier."""

    rscp: Optional[int] = Field(default=UNSET, alias="Rscp")
    """Received Signal Code Power (signal power) (dBm)"""

    path_loss: Optional[int] = Field(default=UNSET, alias="PathLoss")
    """Path loss, or path attenuation, is the reduction in power density of an electromagnetic wave as it propagates
    through space."""


class WcdmaNmrObjDict(TypedDict):
    uarfcndl: int
    psc: int
    utran_cid: int
    rscp: NotRequired[int]
    path_loss: NotRequired[int]
