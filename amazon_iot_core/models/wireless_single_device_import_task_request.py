from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_iotwireless_tag import ApiIotwirelessTag, ApiIotwirelessTagDict
from .enums.positioning import PositioningOrStr
from .sidewalk_single_start_import_info import SidewalkSingleStartImportInfo, SidewalkSingleStartImportInfoDict


class WirelessSingleDeviceImportTaskRequest(SdkBaseModel):
    destination_name: str = Field(alias="DestinationName")
    """The name of the Sidewalk destination that describes the IoT rule to route messages from the device in the import
    task that will be onboarded to AWS IoT Wireless."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The name of the wireless device for which an import task is being started."""

    tags: Optional[list[ApiIotwirelessTag]] = Field(default=UNSET, alias="Tags")
    positioning: Optional[PositioningOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for Sidewalk devices."""

    sidewalk: SidewalkSingleStartImportInfo = Field(alias="Sidewalk")


class WirelessSingleDeviceImportTaskRequestDict(TypedDict):
    destination_name: str
    client_request_token: NotRequired[str]
    device_name: NotRequired[str]
    tags: NotRequired[list[ApiIotwirelessTagDict]]
    positioning: NotRequired[PositioningOrStr]
    sidewalk: SidewalkSingleStartImportInfoDict
