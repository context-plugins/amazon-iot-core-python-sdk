from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.task_status_audit_task_metadata import TaskStatusAuditTaskMetadataOrStr
from .enums.task_type import TaskTypeOrStr


class AuditTaskMetadata(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The ID of this audit."""

    task_status: Optional[TaskStatusAuditTaskMetadataOrStr] = Field(default=UNSET, alias="taskStatus")
    """The status of this audit. One of "IN_PROGRESS", "COMPLETED", "FAILED", or "CANCELED"."""

    task_type: Optional[TaskTypeOrStr] = Field(default=UNSET, alias="taskType")
    """The type of this audit. One of "ON_DEMAND_AUDIT_TASK" or "SCHEDULED_AUDIT_TASK"."""


class AuditTaskMetadataDict(TypedDict):
    task_id: NotRequired[str]
    task_status: NotRequired[TaskStatusAuditTaskMetadataOrStr]
    task_type: NotRequired[TaskTypeOrStr]
