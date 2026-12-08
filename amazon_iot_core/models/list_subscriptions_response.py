from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription_summary import SubscriptionSummary, SubscriptionSummaryDict


class ListSubscriptionsResponse(SdkBaseModel):
    subscriptions: Optional[list[SubscriptionSummary]] = UNSET
    """A list of topic filters and their associated Quality of Service (QoS) levels that the client is subscribed to."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListSubscriptionsResponseDict(TypedDict):
    subscriptions: NotRequired[list[SubscriptionSummaryDict]]
    next_token: NotRequired[str]
