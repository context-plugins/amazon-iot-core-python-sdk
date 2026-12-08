from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.message_type import MessageTypeOrStr


class SidewalkSendDataToDevice(SdkBaseModel):
    seq: Optional[int] = Field(default=UNSET, alias="Seq")
    """The sequence number."""

    message_type: Optional[MessageTypeOrStr] = Field(default=UNSET, alias="MessageType")
    ack_mode_retry_duration_secs: Optional[int] = Field(default=UNSET, alias="AckModeRetryDurationSecs")
    """The duration of time in seconds to retry sending the ACK."""


class SidewalkSendDataToDeviceDict(TypedDict):
    seq: NotRequired[int]
    message_type: NotRequired[MessageTypeOrStr]
    ack_mode_retry_duration_secs: NotRequired[int]
