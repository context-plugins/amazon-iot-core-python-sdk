from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledJobRollout(SdkBaseModel):
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """Displays the start times of the next seven maintenance window occurrences."""


class ScheduledJobRolloutDict(TypedDict):
    start_time: NotRequired[str]
