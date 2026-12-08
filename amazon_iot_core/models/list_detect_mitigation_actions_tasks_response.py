from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detect_mitigation_actions_task_summary import (
    DetectMitigationActionsTaskSummary,
    DetectMitigationActionsTaskSummaryDict,
)


class ListDetectMitigationActionsTasksResponse(SdkBaseModel):
    tasks: Optional[list[DetectMitigationActionsTaskSummary]] = UNSET
    """The collection of ML Detect mitigation tasks that matched the filter criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListDetectMitigationActionsTasksResponseDict(TypedDict):
    tasks: NotRequired[list[DetectMitigationActionsTaskSummaryDict]]
    next_token: NotRequired[str]
