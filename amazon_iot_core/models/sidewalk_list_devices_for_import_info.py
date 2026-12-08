from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_positioning import SidewalkPositioning, SidewalkPositioningDict


class SidewalkListDevicesForImportInfo(SdkBaseModel):
    positioning: Optional[SidewalkPositioning] = Field(default=UNSET, alias="Positioning")


class SidewalkListDevicesForImportInfoDict(TypedDict):
    positioning: NotRequired[SidewalkPositioningDict]
