from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_iotwireless_tag import ApiIotwirelessTag, ApiIotwirelessTagDict
from .enums.positioning_variant_oidcsr import PositioningVariantOidcsrOrStr
from .sidewalk_start_import_info import SidewalkStartImportInfo, SidewalkStartImportInfoDict


class WirelessDeviceImportTaskRequestStartWirelessDeviceImportTask(SdkBaseModel):
    destination_name: str = Field(alias="DestinationName")
    """The name of the Sidewalk destination that describes the IoT rule to route messages from the devices in the import
    task that are onboarded to AWS IoT Wireless."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    tags: Optional[list[ApiIotwirelessTag]] = Field(default=UNSET, alias="Tags")
    positioning: Optional[PositioningVariantOidcsrOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for Sidewalk devices."""

    sidewalk: SidewalkStartImportInfo = Field(alias="Sidewalk")


class WirelessDeviceImportTaskRequestStartWirelessDeviceImportTaskDict(TypedDict):
    destination_name: str
    client_request_token: NotRequired[str]
    tags: NotRequired[list[ApiIotwirelessTagDict]]
    positioning: NotRequired[PositioningVariantOidcsrOrStr]
    sidewalk: SidewalkStartImportInfoDict
