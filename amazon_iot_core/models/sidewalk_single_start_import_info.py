from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_positioning import SidewalkPositioning, SidewalkPositioningDict


class SidewalkSingleStartImportInfo(SdkBaseModel):
    sidewalk_manufacturing_sn: Optional[str] = Field(default=UNSET, alias="SidewalkManufacturingSn")
    """The Sidewalk manufacturing serial number (SMSN) of the device added to the import task."""

    positioning: Optional[SidewalkPositioning] = Field(default=UNSET, alias="Positioning")


class SidewalkSingleStartImportInfoDict(TypedDict):
    sidewalk_manufacturing_sn: NotRequired[str]
    positioning: NotRequired[SidewalkPositioningDict]
