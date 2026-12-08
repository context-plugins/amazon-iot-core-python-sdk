from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.positioning_variant_oidcsr import PositioningVariantOidcsrOrStr
from .imported_wireless_device import ImportedWirelessDevice, ImportedWirelessDeviceDict
from .sidewalk_list_devices_for_import_info import (
    SidewalkListDevicesForImportInfo,
    SidewalkListDevicesForImportInfoDict,
)


class ListDevicesForWirelessDeviceImportTaskResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    destination_name: Optional[str] = Field(default=UNSET, alias="DestinationName")
    """The name of the Sidewalk destination that describes the IoT rule to route messages received from devices in an
    import task that are onboarded to AWS IoT Wireless."""

    positioning: Optional[PositioningVariantOidcsrOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for Sidewalk devices."""

    sidewalk: Optional[SidewalkListDevicesForImportInfo] = Field(default=UNSET, alias="Sidewalk")
    imported_wireless_device_list: Optional[list[ImportedWirelessDevice]] = Field(
        default=UNSET, alias="ImportedWirelessDeviceList"
    )
    """List of wireless devices in an import task and their onboarding status."""


class ListDevicesForWirelessDeviceImportTaskResponseDict(TypedDict):
    next_token: NotRequired[str]
    destination_name: NotRequired[str]
    positioning: NotRequired[PositioningVariantOidcsrOrStr]
    sidewalk: NotRequired[SidewalkListDevicesForImportInfoDict]
    imported_wireless_device_list: NotRequired[list[ImportedWirelessDeviceDict]]
