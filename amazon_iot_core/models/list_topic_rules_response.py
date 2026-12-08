from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .topic_rule_list_item import TopicRuleListItem, TopicRuleListItemDict


class ListTopicRulesResponse(SdkBaseModel):
    rules: Optional[list[TopicRuleListItem]] = UNSET
    """The rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListTopicRulesResponseDict(TypedDict):
    rules: NotRequired[list[TopicRuleListItemDict]]
    next_token: NotRequired[str]
