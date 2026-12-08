from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendDataToWirelessDeviceResponse(SdkBaseModel):
    message_id: Optional[str] = Field(default=UNSET, alias="MessageId")
    """The ID of the message sent to the wireless device."""


class SendDataToWirelessDeviceResponseDict(TypedDict):
    message_id: NotRequired[str]
