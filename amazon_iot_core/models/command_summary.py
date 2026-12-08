from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CommandSummary(SdkBaseModel):
    command_arn: Optional[str] = Field(default=UNSET, alias="commandArn")
    """The Amazon Resource Name (ARN) of the command."""

    command_id: Optional[str] = Field(default=UNSET, alias="commandId")
    """The unique identifier of the command."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the command."""

    deprecated: Optional[bool] = UNSET
    """Indicates whether the command has been deprecated."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp, when the command was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp, when the command was last updated."""

    pending_deletion: Optional[bool] = Field(default=UNSET, alias="pendingDeletion")
    """Indicates whether the command is pending deletion."""


class CommandSummaryDict(TypedDict):
    command_arn: NotRequired[str]
    command_id: NotRequired[str]
    display_name: NotRequired[str]
    deprecated: NotRequired[bool]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    pending_deletion: NotRequired[bool]
