from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .sidewalk_update_import_info import SidewalkUpdateImportInfo, SidewalkUpdateImportInfoDict


class WirelessDeviceImportTaskRequest(SdkBaseModel):
    sidewalk: SidewalkUpdateImportInfo = Field(alias="Sidewalk")


class WirelessDeviceImportTaskRequestDict(TypedDict):
    sidewalk: SidewalkUpdateImportInfoDict
