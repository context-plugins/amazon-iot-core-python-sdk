from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StatusReason(SdkBaseModel):
    reason_code: str = Field(alias="reasonCode")
    """A code that provides additional context for the command execution status."""

    reason_description: Optional[str] = Field(default=UNSET, alias="reasonDescription")
    """A literal string for devices to optionally provide additional information about the reason code for a command
    execution status."""


class StatusReasonDict(TypedDict):
    reason_code: str
    reason_description: NotRequired[str]
