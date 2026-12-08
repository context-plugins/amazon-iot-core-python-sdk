from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_command_executions_api import StatusAwsIoTCommandExecutionsApiOrStr


class CommandExecutionSummary(SdkBaseModel):
    command_arn: Optional[str] = Field(default=UNSET, alias="commandArn")
    """The Amazon Resource Name (ARN) of the command execution."""

    execution_id: Optional[str] = Field(default=UNSET, alias="executionId")
    """The unique identifier of the command execution."""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The Amazon Resource Name (ARN) of the target device for which the command is being executed."""

    status: Optional[StatusAwsIoTCommandExecutionsApiOrStr] = UNSET
    """The status of the command executions."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time at which the command execution was created for the target device."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The date and time at which the command started executing on the target device."""

    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    """The date and time at which the command completed executing on the target device."""


class CommandExecutionSummaryDict(TypedDict):
    command_arn: NotRequired[str]
    execution_id: NotRequired[str]
    target_arn: NotRequired[str]
    status: NotRequired[StatusAwsIoTCommandExecutionsApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
