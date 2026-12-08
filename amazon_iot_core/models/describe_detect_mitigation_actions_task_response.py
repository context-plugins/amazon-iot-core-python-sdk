from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .detect_mitigation_actions_task_summary import (
    DetectMitigationActionsTaskSummary,
    DetectMitigationActionsTaskSummaryDict,
)


class DescribeDetectMitigationActionsTaskResponse(SdkBaseModel):
    task_summary: Optional[DetectMitigationActionsTaskSummary] = Field(default=UNSET, alias="taskSummary")


class DescribeDetectMitigationActionsTaskResponseDict(TypedDict):
    task_summary: NotRequired[DetectMitigationActionsTaskSummaryDict]
