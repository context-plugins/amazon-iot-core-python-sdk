from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action import Action, ActionDict


class TopicRule(SdkBaseModel):
    rule_name: Optional[str] = Field(default=UNSET, alias="ruleName")
    """The name of the rule."""

    sql: Optional[str] = UNSET
    """The SQL statement used to query the topic. When using a SQL query with multiple lines, be sure to escape the
    newline characters."""

    description: Optional[str] = UNSET
    """The description of the rule."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time the rule was created."""

    actions: Optional[list[Action]] = UNSET
    """The actions associated with the rule."""

    rule_disabled: Optional[bool] = Field(default=UNSET, alias="ruleDisabled")
    """Specifies whether the rule is disabled."""

    aws_iot_sql_version: Optional[str] = Field(default=UNSET, alias="awsIotSqlVersion")
    """The version of the SQL rules engine to use when evaluating the rule."""

    error_action: Optional[Action] = Field(default=UNSET, alias="errorAction")


class TopicRuleDict(TypedDict):
    rule_name: NotRequired[str]
    sql: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    actions: NotRequired[list[ActionDict]]
    rule_disabled: NotRequired[bool]
    aws_iot_sql_version: NotRequired[str]
    error_action: NotRequired[ActionDict]
