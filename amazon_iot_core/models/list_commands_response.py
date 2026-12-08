from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .command_summary import CommandSummary, CommandSummaryDict


class ListCommandsResponse(SdkBaseModel):
    commands: Optional[list[CommandSummary]] = UNSET
    """The list of commands."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""


class ListCommandsResponseDict(TypedDict):
    commands: NotRequired[list[CommandSummaryDict]]
    next_token: NotRequired[str]
