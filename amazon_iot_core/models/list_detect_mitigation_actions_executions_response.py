from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detect_mitigation_action_execution import DetectMitigationActionExecution, DetectMitigationActionExecutionDict


class ListDetectMitigationActionsExecutionsResponse(SdkBaseModel):
    actions_executions: Optional[list[DetectMitigationActionExecution]] = Field(
        default=UNSET, alias="actionsExecutions"
    )
    """List of actions executions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListDetectMitigationActionsExecutionsResponseDict(TypedDict):
    actions_executions: NotRequired[list[DetectMitigationActionExecutionDict]]
    next_token: NotRequired[str]
