from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WcdmaLocalId(SdkBaseModel):
    uarfcndl: int = Field(alias="Uarfcndl")
    """WCDMA UTRA Absolute RF Channel Number downlink."""

    psc: int = Field(alias="Psc")
    """Primary Scrambling Code."""


class WcdmaLocalIdDict(TypedDict):
    uarfcndl: int
    psc: int
