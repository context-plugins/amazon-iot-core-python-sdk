from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .command_execution_result import CommandExecutionResult, CommandExecutionResultDict
from .command_parameter_value import CommandParameterValue, CommandParameterValueDict
from .enums.status_get_command_execution_response import StatusGetCommandExecutionResponseOrStr
from .status_reason import StatusReason, StatusReasonDict


class GetCommandExecutionResponse(SdkBaseModel):
    execution_id: Optional[str] = Field(default=UNSET, alias="executionId")
    """The unique identifier of the command execution."""

    command_arn: Optional[str] = Field(default=UNSET, alias="commandArn")
    """The Amazon Resource Number (ARN) of the command. For example, arn:aws:iot:::command/"""

    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The Amazon Resource Number (ARN) of the device on which the command execution is being performed."""

    status: Optional[StatusGetCommandExecutionResponseOrStr] = UNSET
    """The status of the command execution. After your devices receive the command and start performing the operations
    specified in the command, it can use the UpdateCommandExecution MQTT API to update the status information."""

    status_reason: Optional[StatusReason] = Field(default=UNSET, alias="statusReason")
    result: Optional[dict[str, CommandExecutionResult]] = UNSET
    """The result value for the current state of the command execution. The status provides information about the
    progress of the command execution. The device can use the result field to share additional details about the
    execution such as a return value of a remote function call. If you use the AWS-IoT-FleetWise namespace, then this
    field is not applicable in the API response."""

    parameters: Optional[dict[str, CommandParameterValue]] = UNSET
    """The list of parameters that the StartCommandExecution API used when performing the command on the device."""

    execution_timeout_seconds: Optional[int] = Field(default=UNSET, alias="executionTimeoutSeconds")
    """Specifies the amount of time in seconds that the device can take to finish a command execution. A timer starts
    when the command execution is created. If the command execution status is not set to another terminal state before
    the timer expires, it will automatically update to TIMED_OUT."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp, when the command execution was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp, when the command execution was last updated."""

    started_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startedAt")
    """The timestamp, when the command execution was started."""

    completed_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="completedAt")
    """The timestamp, when the command execution was completed."""

    time_to_live: Optional[RFC3339DateTime] = Field(default=UNSET, alias="timeToLive")
    """The time to live (TTL) parameter that indicates the duration for which executions will be retained in your
    account. The default value is six months."""


class GetCommandExecutionResponseDict(TypedDict):
    execution_id: NotRequired[str]
    command_arn: NotRequired[str]
    target_arn: NotRequired[str]
    status: NotRequired[StatusGetCommandExecutionResponseOrStr]
    status_reason: NotRequired[StatusReasonDict]
    result: NotRequired[dict[str, CommandExecutionResultDict]]
    parameters: NotRequired[dict[str, CommandParameterValueDict]]
    execution_timeout_seconds: NotRequired[int]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    started_at: NotRequired[RFC3339DateTime]
    completed_at: NotRequired[RFC3339DateTime]
    time_to_live: NotRequired[RFC3339DateTime]
