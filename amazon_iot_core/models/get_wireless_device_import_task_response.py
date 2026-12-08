from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.positioning_aws_io_t_wireless_device_import_task_api import (
    PositioningAwsIoTWirelessDeviceImportTaskApiOrStr,
)
from .enums.status_aws_io_t_wireless_device_import_task_api import StatusAwsIoTWirelessDeviceImportTaskApiOrStr
from .sidewalk_get_start_import_info import SidewalkGetStartImportInfo, SidewalkGetStartImportInfoDict


class GetWirelessDeviceImportTaskResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the import task for which information is retrieved."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN (Amazon Resource Name) of the import task."""

    destination_name: Optional[str] = Field(default=UNSET, alias="DestinationName")
    """The name of the destination that's assigned to the wireless devices in the import task."""

    positioning: Optional[PositioningAwsIoTWirelessDeviceImportTaskApiOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for LoRaWAN and Sidewalk devices."""

    sidewalk: Optional[SidewalkGetStartImportInfo] = Field(default=UNSET, alias="Sidewalk")
    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time at which the import task was created."""

    status: Optional[StatusAwsIoTWirelessDeviceImportTaskApiOrStr] = Field(default=UNSET, alias="Status")
    """The import task status."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """The reason for the provided status information, such as a validation error that causes the import task to
    fail."""

    initialized_imported_device_count: Optional[int] = Field(default=UNSET, alias="InitializedImportedDeviceCount")
    """The number of devices in the import task that are waiting for the control log to start processing."""

    pending_imported_device_count: Optional[int] = Field(default=UNSET, alias="PendingImportedDeviceCount")
    """The number of devices in the import task that are waiting in the import task queue to be onboarded."""

    onboarded_imported_device_count: Optional[int] = Field(default=UNSET, alias="OnboardedImportedDeviceCount")
    """The number of devices in the import task that have been onboarded to the import task."""

    failed_imported_device_count: Optional[int] = Field(default=UNSET, alias="FailedImportedDeviceCount")
    """The number of devices in the import task that failed to onboard to the import task."""


class GetWirelessDeviceImportTaskResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    destination_name: NotRequired[str]
    positioning: NotRequired[PositioningAwsIoTWirelessDeviceImportTaskApiOrStr]
    sidewalk: NotRequired[SidewalkGetStartImportInfoDict]
    creation_time: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAwsIoTWirelessDeviceImportTaskApiOrStr]
    status_reason: NotRequired[str]
    initialized_imported_device_count: NotRequired[int]
    pending_imported_device_count: NotRequired[int]
    onboarded_imported_device_count: NotRequired[int]
    failed_imported_device_count: NotRequired[int]
