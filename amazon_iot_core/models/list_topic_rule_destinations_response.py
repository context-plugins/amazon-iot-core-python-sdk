from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .topic_rule_destination_summary import TopicRuleDestinationSummary, TopicRuleDestinationSummaryDict


class ListTopicRuleDestinationsResponse(SdkBaseModel):
    destination_summaries: Optional[list[TopicRuleDestinationSummary]] = Field(
        default=UNSET, alias="destinationSummaries"
    )
    """Information about a topic rule destination."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListTopicRuleDestinationsResponseDict(TypedDict):
    destination_summaries: NotRequired[list[TopicRuleDestinationSummaryDict]]
    next_token: NotRequired[str]
