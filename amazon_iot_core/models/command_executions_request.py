from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.namespace import NamespaceOrStr
from .enums.sort_order import SortOrderOrStr
from .enums.status_command_executions_request import StatusCommandExecutionsRequestOrStr
from .time_filter import TimeFilter, TimeFilterDict


class CommandExecutionsRequest(SdkBaseModel):
    namespace: Optional[NamespaceOrStr] = UNSET
    """The namespace of the command."""

    status: Optional[StatusCommandExecutionsRequestOrStr] = UNSET
    """List all command executions for the device that have a particular status. For example, you can filter the list to
    display only command executions that have failed or timed out."""

    sort_order: Optional[SortOrderOrStr] = Field(default=UNSET, alias="sortOrder")
    """Specify whether to list the command executions that were created in the ascending or descending order. By
    default, the API returns all commands in the descending order based on the start time or completion time of the
    executions, that are determined by the startTimeFilter and completeTimeFilter parameters."""

    started_time_filter: Optional[TimeFilter] = Field(default=UNSET, alias="startedTimeFilter")
    completed_time_filter: Optional[TimeFilter] = Field(default=UNSET, alias="completedTimeFilter")
    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The Amazon Resource Number (ARN) of the target device. You can use this information to list all command
    executions for a particular device."""

    command_arn: Optional[str] = Field(default=UNSET, alias="commandArn")
    """The Amazon Resource Number (ARN) of the command. You can use this information to list all command executions for
    a particular command."""


class CommandExecutionsRequestDict(TypedDict):
    namespace: NotRequired[NamespaceOrStr]
    status: NotRequired[StatusCommandExecutionsRequestOrStr]
    sort_order: NotRequired[SortOrderOrStr]
    started_time_filter: NotRequired[TimeFilterDict]
    completed_time_filter: NotRequired[TimeFilterDict]
    target_arn: NotRequired[str]
    command_arn: NotRequired[str]
