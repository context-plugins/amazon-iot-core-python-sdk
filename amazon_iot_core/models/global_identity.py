from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GlobalIdentity(SdkBaseModel):
    lac: int = Field(alias="Lac")
    """Location area code of the global identity."""

    geran_cid: int = Field(alias="GeranCid")
    """GERAN (GSM EDGE Radio Access Network) cell global identifier."""


class GlobalIdentityDict(TypedDict):
    lac: int
    geran_cid: int
