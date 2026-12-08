from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_send_data_to_device import LoRaWanSendDataToDevice, LoRaWanSendDataToDeviceDict


class DownlinkQueueMessage(SdkBaseModel):
    message_id: Optional[str] = Field(default=UNSET, alias="MessageId")
    """The message ID assigned by IoT Wireless to each downlink message, which helps identify the message."""

    transmit_mode: Optional[int] = Field(default=UNSET, alias="TransmitMode")
    """The transmit mode to use for sending data to the wireless device. This can be 0 for UM (unacknowledge mode) or 1
    for AM (acknowledge mode)."""

    received_at: Optional[str] = Field(default=UNSET, alias="ReceivedAt")
    """The time at which Iot Wireless received the downlink message."""

    lo_ra_wan: Optional[LoRaWanSendDataToDevice] = Field(default=UNSET, alias="LoRaWAN")


class DownlinkQueueMessageDict(TypedDict):
    message_id: NotRequired[str]
    transmit_mode: NotRequired[int]
    received_at: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanSendDataToDeviceDict]
