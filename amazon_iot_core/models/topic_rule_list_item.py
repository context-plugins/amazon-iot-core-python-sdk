from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TopicRuleListItem(SdkBaseModel):
    rule_arn: Optional[str] = Field(default=UNSET, alias="ruleArn")
    """The rule ARN."""

    rule_name: Optional[str] = Field(default=UNSET, alias="ruleName")
    """The name of the rule."""

    topic_pattern: Optional[str] = Field(default=UNSET, alias="topicPattern")
    """The pattern for the topic names that apply."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time the rule was created."""

    rule_disabled: Optional[bool] = Field(default=UNSET, alias="ruleDisabled")
    """Specifies whether the rule is disabled."""


class TopicRuleListItemDict(TypedDict):
    rule_arn: NotRequired[str]
    rule_name: NotRequired[str]
    topic_pattern: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    rule_disabled: NotRequired[bool]
