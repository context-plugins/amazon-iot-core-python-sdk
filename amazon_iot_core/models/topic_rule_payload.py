from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict


class TopicRulePayload(SdkBaseModel):
    sql: str
    """The SQL statement used to query the topic. For more information, see IoT SQL Reference in the IoT Developer
    Guide."""

    description: Optional[str] = UNSET
    """The description of the rule."""

    actions: list[Action]
    """The actions associated with the rule."""

    rule_disabled: Optional[bool] = Field(default=UNSET, alias="ruleDisabled")
    """Specifies whether the rule is disabled."""

    aws_iot_sql_version: Optional[str] = Field(default=UNSET, alias="awsIotSqlVersion")
    """The version of the SQL rules engine to use when evaluating the rule."""

    error_action: Optional[Action] = Field(default=UNSET, alias="errorAction")


class TopicRulePayloadDict(TypedDict):
    sql: str
    description: NotRequired[str]
    actions: list[ActionDict]
    rule_disabled: NotRequired[bool]
    aws_iot_sql_version: NotRequired[str]
    error_action: NotRequired[ActionDict]
