from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CdmaLocalId(SdkBaseModel):
    pn_offset: int = Field(alias="PnOffset")
    """Pseudo-noise offset, which is a characteristic of the signal from a cell on a radio tower."""

    cdma_channel: int = Field(alias="CdmaChannel")
    """CDMA channel information."""


class CdmaLocalIdDict(TypedDict):
    pn_offset: int
    cdma_channel: int
