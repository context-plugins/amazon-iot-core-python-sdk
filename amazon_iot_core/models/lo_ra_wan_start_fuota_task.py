from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LoRaWanStartFuotaTask(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")


class LoRaWanStartFuotaTaskDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
