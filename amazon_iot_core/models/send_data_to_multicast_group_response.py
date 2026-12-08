from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SendDataToMulticastGroupResponse(SdkBaseModel):
    message_id: Optional[str] = Field(default=UNSET, alias="MessageId")


class SendDataToMulticastGroupResponseDict(TypedDict):
    message_id: NotRequired[str]
