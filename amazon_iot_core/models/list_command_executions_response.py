from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .command_execution_summary import CommandExecutionSummary, CommandExecutionSummaryDict


class ListCommandExecutionsResponse(SdkBaseModel):
    command_executions: Optional[list[CommandExecutionSummary]] = Field(default=UNSET, alias="commandExecutions")
    """The list of command executions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListCommandExecutionsResponseDict(TypedDict):
    command_executions: NotRequired[list[CommandExecutionSummaryDict]]
    next_token: NotRequired[str]
