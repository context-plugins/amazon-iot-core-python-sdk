from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .detect_mitigation_actions_task_statistics import (
    DetectMitigationActionsTaskStatistics,
    DetectMitigationActionsTaskStatisticsDict,
)
from .detect_mitigation_actions_task_target import (
    DetectMitigationActionsTaskTarget,
    DetectMitigationActionsTaskTargetDict,
)
from .enums.task_status_aws_io_t_detect_api import TaskStatusAwsIoTDetectApiOrStr
from .mitigation_action import MitigationAction, MitigationActionDict
from .violation_event_occurrence_range import ViolationEventOccurrenceRange, ViolationEventOccurrenceRangeDict


class DetectMitigationActionsTaskSummary(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The unique identifier of the task."""

    task_status: Optional[TaskStatusAwsIoTDetectApiOrStr] = Field(default=UNSET, alias="taskStatus")
    """The status of the task."""

    task_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="taskStartTime")
    """The date the task started."""

    task_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="taskEndTime")
    """The date the task ended."""

    target: Optional[DetectMitigationActionsTaskTarget] = UNSET
    violation_event_occurrence_range: Optional[ViolationEventOccurrenceRange] = Field(
        default=UNSET, alias="violationEventOccurrenceRange"
    )
    only_active_violations_included: Optional[bool] = Field(default=UNSET, alias="onlyActiveViolationsIncluded")
    """Includes only active violations."""

    suppressed_alerts_included: Optional[bool] = Field(default=UNSET, alias="suppressedAlertsIncluded")
    """Includes suppressed alerts."""

    actions_definition: Optional[list[MitigationAction]] = Field(default=UNSET, alias="actionsDefinition")
    """The definition of the actions."""

    task_statistics: Optional[DetectMitigationActionsTaskStatistics] = Field(default=UNSET, alias="taskStatistics")


class DetectMitigationActionsTaskSummaryDict(TypedDict):
    task_id: NotRequired[str]
    task_status: NotRequired[TaskStatusAwsIoTDetectApiOrStr]
    task_start_time: NotRequired[RFC3339DateTime]
    task_end_time: NotRequired[RFC3339DateTime]
    target: NotRequired[DetectMitigationActionsTaskTargetDict]
    violation_event_occurrence_range: NotRequired[ViolationEventOccurrenceRangeDict]
    only_active_violations_included: NotRequired[bool]
    suppressed_alerts_included: NotRequired[bool]
    actions_definition: NotRequired[list[MitigationActionDict]]
    task_statistics: NotRequired[DetectMitigationActionsTaskStatisticsDict]
