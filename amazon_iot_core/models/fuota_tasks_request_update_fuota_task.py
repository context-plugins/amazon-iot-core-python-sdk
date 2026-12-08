from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_fuota_task import LoRaWanFuotaTask, LoRaWanFuotaTaskDict


class FuotaTasksRequestUpdateFuotaTask(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    lo_ra_wan: Optional[LoRaWanFuotaTask] = Field(default=UNSET, alias="LoRaWAN")
    firmware_update_image: Optional[str] = Field(default=UNSET, alias="FirmwareUpdateImage")
    firmware_update_role: Optional[str] = Field(default=UNSET, alias="FirmwareUpdateRole")
    redundancy_percent: Optional[int] = Field(default=UNSET, alias="RedundancyPercent")
    fragment_size_bytes: Optional[int] = Field(default=UNSET, alias="FragmentSizeBytes")
    fragment_interval_ms: Optional[int] = Field(default=UNSET, alias="FragmentIntervalMS")
    descriptor: Optional[str] = Field(default=UNSET, alias="Descriptor")


class FuotaTasksRequestUpdateFuotaTaskDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanFuotaTaskDict]
    firmware_update_image: NotRequired[str]
    firmware_update_role: NotRequired[str]
    redundancy_percent: NotRequired[int]
    fragment_size_bytes: NotRequired[int]
    fragment_interval_ms: NotRequired[int]
    descriptor: NotRequired[str]
