from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_iotwireless_tag import ApiIotwirelessTag, ApiIotwirelessTagDict
from .lo_ra_wan_fuota_task import LoRaWanFuotaTask, LoRaWanFuotaTaskDict


class FuotaTasksRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    lo_ra_wan: Optional[LoRaWanFuotaTask] = Field(default=UNSET, alias="LoRaWAN")
    firmware_update_image: str = Field(alias="FirmwareUpdateImage")
    firmware_update_role: str = Field(alias="FirmwareUpdateRole")
    tags: Optional[list[ApiIotwirelessTag]] = Field(default=UNSET, alias="Tags")
    redundancy_percent: Optional[int] = Field(default=UNSET, alias="RedundancyPercent")
    fragment_size_bytes: Optional[int] = Field(default=UNSET, alias="FragmentSizeBytes")
    fragment_interval_ms: Optional[int] = Field(default=UNSET, alias="FragmentIntervalMS")
    descriptor: Optional[str] = Field(default=UNSET, alias="Descriptor")


class FuotaTasksRequestDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    client_request_token: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanFuotaTaskDict]
    firmware_update_image: str
    firmware_update_role: str
    tags: NotRequired[list[ApiIotwirelessTagDict]]
    redundancy_percent: NotRequired[int]
    fragment_size_bytes: NotRequired[int]
    fragment_interval_ms: NotRequired[int]
    descriptor: NotRequired[str]
