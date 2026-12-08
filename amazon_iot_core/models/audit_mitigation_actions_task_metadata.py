from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.task_status import TaskStatusOrStr


class AuditMitigationActionsTaskMetadata(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The unique identifier for the task."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time at which the audit mitigation actions task was started."""

    task_status: Optional[TaskStatusOrStr] = Field(default=UNSET, alias="taskStatus")
    """The current state of the audit mitigation actions task."""


class AuditMitigationActionsTaskMetadataDict(TypedDict):
    task_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    task_status: NotRequired[TaskStatusOrStr]
