from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class LteLocalId(SdkBaseModel):
    pci: int = Field(alias="Pci")
    """Physical cell ID."""

    earfcn: int = Field(alias="Earfcn")
    """Evolved universal terrestrial radio access (E-UTRA) absolute radio frequency channel number (FCN)."""


class LteLocalIdDict(TypedDict):
    pci: int
    earfcn: int
