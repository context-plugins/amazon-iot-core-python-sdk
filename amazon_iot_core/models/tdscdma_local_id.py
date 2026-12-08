from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TdscdmaLocalId(SdkBaseModel):
    uarfcn: int = Field(alias="Uarfcn")
    """TD-SCDMA UTRA (Universal Terrestrial Radio Access Network) absolute RF channel number (UARFCN)."""

    cell_params: int = Field(alias="CellParams")
    """Cell parameters for TD-SCDMA."""


class TdscdmaLocalIdDict(TypedDict):
    uarfcn: int
    cell_params: int
