from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.positioning_variant_oidcsr import PositioningVariantOidcsrOrStr
from .enums.status_wireless_device_import_task import StatusWirelessDeviceImportTaskOrStr
from .sidewalk_get_start_import_info import SidewalkGetStartImportInfo, SidewalkGetStartImportInfoDict


class WirelessDeviceImportTaskAwsIoTWirelessDeviceImportTaskApi(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the wireless device import task."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN (Amazon Resource Name) of the wireless device import task."""

    destination_name: Optional[str] = Field(default=UNSET, alias="DestinationName")
    """The name of the Sidewalk destination that that describes the IoT rule to route messages from the device in the
    import task that will be onboarded to AWS IoT Wireless"""

    positioning: Optional[PositioningVariantOidcsrOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for Sidewalk devices."""

    sidewalk: Optional[SidewalkGetStartImportInfo] = Field(default=UNSET, alias="Sidewalk")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time at which the import task was created."""

    status: Optional[StatusWirelessDeviceImportTaskOrStr] = Field(default=UNSET, alias="Status")
    """The status information of the wireless device import task."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason that provides additional information about the import task status."""

    initialized_imported_device_count: Optional[int] = Field(default=UNSET, alias="InitializedImportedDeviceCount")
    """The summary information of count of wireless devices that are waiting for the control log to be added to an
    import task."""

    pending_imported_device_count: Optional[int] = Field(default=UNSET, alias="PendingImportedDeviceCount")
    """The summary information of count of wireless devices in an import task that are waiting in the queue to be
    onboarded."""

    onboarded_imported_device_count: Optional[int] = Field(default=UNSET, alias="OnboardedImportedDeviceCount")
    """The summary information of count of wireless devices in an import task that have been onboarded to the import
    task."""

    failed_imported_device_count: Optional[int] = Field(default=UNSET, alias="FailedImportedDeviceCount")
    """The summary information of count of wireless devices in an import task that failed to onboarded to the import
    task."""


class WirelessDeviceImportTaskAwsIoTWirelessDeviceImportTaskApiDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    destination_name: NotRequired[str]
    positioning: NotRequired[PositioningVariantOidcsrOrStr]
    sidewalk: NotRequired[SidewalkGetStartImportInfoDict]
    creation_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusWirelessDeviceImportTaskOrStr]
    status_reason: NotRequired[str]
    initialized_imported_device_count: NotRequired[int]
    pending_imported_device_count: NotRequired[int]
    onboarded_imported_device_count: NotRequired[int]
    failed_imported_device_count: NotRequired[int]
