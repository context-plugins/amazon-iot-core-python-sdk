from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .retained_message_summary import RetainedMessageSummary, RetainedMessageSummaryDict


class ListRetainedMessagesResponse(SdkBaseModel):
    retained_topics: Optional[list[RetainedMessageSummary]] = Field(default=UNSET, alias="retainedTopics")
    """A summary list the account's retained messages. The information returned doesn't include the message payloads of
    the retained messages."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListRetainedMessagesResponseDict(TypedDict):
    retained_topics: NotRequired[list[RetainedMessageSummaryDict]]
    next_token: NotRequired[str]
