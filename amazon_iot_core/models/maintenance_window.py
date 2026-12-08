from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MaintenanceWindow(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    """Displays the start time of the next maintenance window."""

    duration_in_minutes: int = Field(alias="durationInMinutes")
    """Displays the duration of the next maintenance window."""


class MaintenanceWindowDict(TypedDict):
    start_time: str
    duration_in_minutes: int
