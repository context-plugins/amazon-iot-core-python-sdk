from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .audit_mitigation_actions_task_target import AuditMitigationActionsTaskTarget, AuditMitigationActionsTaskTargetDict
from .enums.task_status_describe_audit_mitigation_actions_task_response import (
    TaskStatusDescribeAuditMitigationActionsTaskResponseOrStr,
)
from .mitigation_action import MitigationAction, MitigationActionDict
from .task_statistics_for_audit_check import TaskStatisticsForAuditCheck, TaskStatisticsForAuditCheckDict


class DescribeAuditMitigationActionsTaskResponse(SdkBaseModel):
    task_status: Optional[TaskStatusDescribeAuditMitigationActionsTaskResponseOrStr] = Field(
        default=UNSET, alias="taskStatus"
    )
    """The current status of the task."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The date and time when the task was started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The date and time when the task was completed or canceled."""

    task_statistics: Optional[dict[str, TaskStatisticsForAuditCheck]] = Field(default=UNSET, alias="taskStatistics")
    """Aggregate counts of the results when the mitigation tasks were applied to the findings for this audit mitigation
    actions task."""

    target: Optional[AuditMitigationActionsTaskTarget] = UNSET
    audit_check_to_actions_mapping: Optional[dict[str, Any]] = Field(default=UNSET, alias="auditCheckToActionsMapping")
    """Specifies the mitigation actions that should be applied to specific audit checks."""

    actions_definition: Optional[list[MitigationAction]] = Field(default=UNSET, alias="actionsDefinition")
    """Specifies the mitigation actions and their parameters that are applied as part of this task."""


class DescribeAuditMitigationActionsTaskResponseDict(TypedDict):
    task_status: NotRequired[TaskStatusDescribeAuditMitigationActionsTaskResponseOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    task_statistics: NotRequired[dict[str, TaskStatisticsForAuditCheckDict]]
    target: NotRequired[AuditMitigationActionsTaskTargetDict]
    audit_check_to_actions_mapping: NotRequired[dict[str, Any]]
    actions_definition: NotRequired[list[MitigationActionDict]]
