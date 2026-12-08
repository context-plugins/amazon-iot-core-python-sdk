from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .imported_sidewalk_device import ImportedSidewalkDevice, ImportedSidewalkDeviceDict


class ImportedWirelessDevice(SdkBaseModel):
    sidewalk: Optional[ImportedSidewalkDevice] = Field(default=UNSET, alias="Sidewalk")


class ImportedWirelessDeviceDict(TypedDict):
    sidewalk: NotRequired[ImportedSidewalkDeviceDict]
