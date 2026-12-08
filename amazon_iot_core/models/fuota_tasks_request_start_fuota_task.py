from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_start_fuota_task import LoRaWanStartFuotaTask, LoRaWanStartFuotaTaskDict


class FuotaTasksRequestStartFuotaTask(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanStartFuotaTask] = Field(default=UNSET, alias="LoRaWAN")


class FuotaTasksRequestStartFuotaTaskDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanStartFuotaTaskDict]
