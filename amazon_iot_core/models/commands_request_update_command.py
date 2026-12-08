from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CommandsRequestUpdateCommand(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The new user-friendly name to use in the console for the command."""

    description: Optional[str] = UNSET
    """A short text description of the command."""

    deprecated: Optional[bool] = UNSET
    """A boolean that you can use to specify whether to deprecate a command."""


class CommandsRequestUpdateCommandDict(TypedDict):
    display_name: NotRequired[str]
    description: NotRequired[str]
    deprecated: NotRequired[bool]
