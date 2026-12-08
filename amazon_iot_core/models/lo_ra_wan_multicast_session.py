from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LoRaWanMulticastSession(SdkBaseModel):
    dl_dr: Optional[int] = Field(default=UNSET, alias="DlDr")
    dl_freq: Optional[int] = Field(default=UNSET, alias="DlFreq")
    session_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SessionStartTime")
    session_timeout: Optional[int] = Field(default=UNSET, alias="SessionTimeout")
    ping_slot_period: Optional[int] = Field(default=UNSET, alias="PingSlotPeriod")
    """The PingSlotPeriod value."""


class LoRaWanMulticastSessionDict(TypedDict):
    dl_dr: NotRequired[int]
    dl_freq: NotRequired[int]
    session_start_time: NotRequired[RFC3339DateTime]
    session_timeout: NotRequired[int]
    ping_slot_period: NotRequired[int]
