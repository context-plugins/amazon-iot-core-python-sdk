from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class AuditMitigationActionExecutionMetadata(SdkBaseModel):
    task_id: Optional[str] = Field(default=UNSET, alias="taskId")
    """The unique identifier for the task that applies the mitigation action."""

    finding_id: Optional[str] = Field(default=UNSET, alias="findingId")
    """The unique identifier for the findings to which the task and associated mitigation action are applied."""

    action_name: Optional[str] = Field(default=UNSET, alias="actionName")
    """The friendly name of the mitigation action being applied by the task."""

    action_id: Optional[str] = Field(default=UNSET, alias="actionId")
    """The unique identifier for the mitigation action being applied by the task."""

    status: Optional[StatusOrStr] = UNSET
    """The current status of the task being executed."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The date and time when the task was started."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The date and time when the task was completed or canceled. Blank if the task is still running."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """If an error occurred, the code that indicates which type of error occurred."""

    message: Optional[str] = UNSET
    """If an error occurred, a message that describes the error."""


class AuditMitigationActionExecutionMetadataDict(TypedDict):
    task_id: NotRequired[str]
    finding_id: NotRequired[str]
    action_name: NotRequired[str]
    action_id: NotRequired[str]
    status: NotRequired[StatusOrStr]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    error_code: NotRequired[str]
    message: NotRequired[str]
