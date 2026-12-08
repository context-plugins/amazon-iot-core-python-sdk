from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_fuota_tasks_api import StatusAwsIoTFuotaTasksApiOrStr
from .lo_ra_wan_fuota_task_get_info import LoRaWanFuotaTaskGetInfo, LoRaWanFuotaTaskGetInfoDict


class GetFuotaTaskResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    id: Optional[str] = Field(default=UNSET, alias="Id")
    status: Optional[StatusAwsIoTFuotaTasksApiOrStr] = Field(default=UNSET, alias="Status")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    lo_ra_wan: Optional[LoRaWanFuotaTaskGetInfo] = Field(default=UNSET, alias="LoRaWAN")
    firmware_update_image: Optional[str] = Field(default=UNSET, alias="FirmwareUpdateImage")
    firmware_update_role: Optional[str] = Field(default=UNSET, alias="FirmwareUpdateRole")
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    redundancy_percent: Optional[int] = Field(default=UNSET, alias="RedundancyPercent")
    fragment_size_bytes: Optional[int] = Field(default=UNSET, alias="FragmentSizeBytes")
    fragment_interval_ms: Optional[int] = Field(default=UNSET, alias="FragmentIntervalMS")
    descriptor: Optional[str] = Field(default=UNSET, alias="Descriptor")


class GetFuotaTaskResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
    status: NotRequired[StatusAwsIoTFuotaTasksApiOrStr]
    name: NotRequired[str]
    description: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanFuotaTaskGetInfoDict]
    firmware_update_image: NotRequired[str]
    firmware_update_role: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    redundancy_percent: NotRequired[int]
    fragment_size_bytes: NotRequired[int]
    fragment_interval_ms: NotRequired[int]
    descriptor: NotRequired[str]
