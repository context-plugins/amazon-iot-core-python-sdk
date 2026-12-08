from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TdscdmaNmrObj(SdkBaseModel):
    uarfcn: int = Field(alias="Uarfcn")
    """TD-SCDMA UTRA (Universal Terrestrial Radio Access Network) absolute RF channel number."""

    cell_params: int = Field(alias="CellParams")
    """Cell parameters for TD-SCDMA network measurement reports object."""

    utran_cid: Optional[int] = Field(default=UNSET, alias="UtranCid")
    """UTRAN (UMTS Terrestrial Radio Access Network) cell global identifier."""

    rscp: Optional[int] = Field(default=UNSET, alias="Rscp")
    """Code power of the received signal, measured in decibel-milliwatts (dBm)."""

    path_loss: Optional[int] = Field(default=UNSET, alias="PathLoss")
    """Path loss, or path attenuation, is the reduction in power density of an electromagnetic wave as it propagates
    through space."""


class TdscdmaNmrObjDict(TypedDict):
    uarfcn: int
    cell_params: int
    utran_cid: NotRequired[int]
    rscp: NotRequired[int]
    path_loss: NotRequired[int]
