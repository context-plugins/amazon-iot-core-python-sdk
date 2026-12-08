from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GsmLocalId(SdkBaseModel):
    bsic: int = Field(alias="Bsic")
    """GSM base station identity code (BSIC)."""

    bcch: int = Field(alias="Bcch")
    """GSM broadcast control channel."""


class GsmLocalIdDict(TypedDict):
    bsic: int
    bcch: int
