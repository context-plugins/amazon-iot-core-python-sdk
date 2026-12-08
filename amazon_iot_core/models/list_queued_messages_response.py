from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .downlink_queue_message import DownlinkQueueMessage, DownlinkQueueMessageDict


class ListQueuedMessagesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """To retrieve the next set of results, the nextToken value from a previous response; otherwise null to receive the
    first set of results."""

    downlink_queue_messages_list: Optional[list[DownlinkQueueMessage]] = Field(
        default=UNSET, alias="DownlinkQueueMessagesList"
    )
    """The messages in the downlink queue."""


class ListQueuedMessagesResponseDict(TypedDict):
    next_token: NotRequired[str]
    downlink_queue_messages_list: NotRequired[list[DownlinkQueueMessageDict]]
