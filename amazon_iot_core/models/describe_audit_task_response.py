from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .audit_check_details import AuditCheckDetails, AuditCheckDetailsDict
from .enums.task_status_describe_audit_task_response import TaskStatusDescribeAuditTaskResponseOrStr
from .enums.task_type_describe_audit_task_response import TaskTypeDescribeAuditTaskResponseOrStr
from .task_statistics import TaskStatistics, TaskStatisticsDict


class DescribeAuditTaskResponse(SdkBaseModel):
    task_status: Optional[TaskStatusDescribeAuditTaskResponseOrStr] = Field(default=UNSET, alias="taskStatus")
    """The status of the audit: one of "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED"."""

    task_type: Optional[TaskTypeDescribeAuditTaskResponseOrStr] = Field(default=UNSET, alias="taskType")
    """The type of audit: "ON_DEMAND_AUDIT_TASK" or "SCHEDULED_AUDIT_TASK"."""

    task_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="taskStartTime")
    """The time the audit started."""

    task_statistics: Optional[TaskStatistics] = Field(default=UNSET, alias="taskStatistics")
    scheduled_audit_name: Optional[str] = Field(default=UNSET, alias="scheduledAuditName")
    """The name of the scheduled audit (only if the audit was a scheduled audit)."""

    audit_details: Optional[dict[str, AuditCheckDetails]] = Field(default=UNSET, alias="auditDetails")
    """Detailed information about each check performed during this audit."""


class DescribeAuditTaskResponseDict(TypedDict):
    task_status: NotRequired[TaskStatusDescribeAuditTaskResponseOrStr]
    task_type: NotRequired[TaskTypeDescribeAuditTaskResponseOrStr]
    task_start_time: NotRequired[RFC3339DateTime]
    task_statistics: NotRequired[TaskStatisticsDict]
    scheduled_audit_name: NotRequired[str]
    audit_details: NotRequired[dict[str, AuditCheckDetailsDict]]
