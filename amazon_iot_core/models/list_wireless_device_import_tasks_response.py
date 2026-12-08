from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .wireless_device_import_task import WirelessDeviceImportTask, WirelessDeviceImportTaskDict


class ListWirelessDeviceImportTasksResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    wireless_device_import_task_list: Optional[list[WirelessDeviceImportTask]] = Field(
        default=UNSET, alias="WirelessDeviceImportTaskList"
    )
    """List of import tasks and summary information of onboarding status of devices in each import task."""


class ListWirelessDeviceImportTasksResponseDict(TypedDict):
    next_token: NotRequired[str]
    wireless_device_import_task_list: NotRequired[list[WirelessDeviceImportTaskDict]]
