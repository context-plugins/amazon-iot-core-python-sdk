from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .topic_rule import TopicRule, TopicRuleDict


class GetTopicRuleResponse(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="ruleArn")
    """The rule ARN."""

    rule: Optional[TopicRule] = UNSET


class GetTopicRuleResponseDict(TypedDict):
    rule_arn: NotRequired[str]
    rule: NotRequired[TopicRuleDict]
