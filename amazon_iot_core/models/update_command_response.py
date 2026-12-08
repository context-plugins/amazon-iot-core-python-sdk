from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UpdateCommandResponse(SdkBaseModel):
    command_id: Optional[str] = Field(default=UNSET, alias="commandId")
    """The unique identifier of the command."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The updated user-friendly display name in the console for the command."""

    description: Optional[str] = UNSET
    """The updated text description of the command."""

    deprecated: Optional[bool] = UNSET
    """The boolean that indicates whether the command was deprecated."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time (epoch timestamp in seconds) when the command was last updated."""


class UpdateCommandResponseDict(TypedDict):
    command_id: NotRequired[str]
    display_name: NotRequired[str]
    description: NotRequired[str]
    deprecated: NotRequired[bool]
    last_updated_at: NotRequired[RFC3339DateTime]
