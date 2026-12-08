from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.end_behavior import EndBehaviorOrStr
from .maintenance_window import MaintenanceWindow, MaintenanceWindowDict


class SchedulingConfig(SdkBaseModel):
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The time a job will begin rollout of the job document to all devices in the target group for a job. The startTime
    can be scheduled up to a year in advance and must be scheduled a minimum of thirty minutes from the current time.
    The date and time format for the startTime is YYYY-MM-DD for the date and HH:MM for the time. For more information
    on the syntax for startTime when using an API command or the Command Line Interface, see Timestamp."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The time a job will stop rollout of the job document to all devices in the target group for a job. The endTime
    must take place no later than two years from the current time and be scheduled a minimum of thirty minutes from the
    current time. The minimum duration between startTime and endTime is thirty minutes. The maximum duration between
    startTime and endTime is two years. The date and time format for the endTime is YYYY-MM-DD for the date and HH:MM
    for the time. For more information on the syntax for endTime when using an API command or the Command Line
    Interface, see Timestamp."""

    end_behavior: Optional[EndBehaviorOrStr] = Field(default=UNSET, alias="endBehavior")
    """Specifies the end behavior for all job executions after a job reaches the selected endTime. If endTime is not
    selected when creating the job, then endBehavior does not apply."""

    maintenance_windows: Optional[list[MaintenanceWindow]] = Field(default=UNSET, alias="maintenanceWindows")
    """An optional configuration within the SchedulingConfig to setup a recurring maintenance window with a
    predetermined start time and duration for the rollout of a job document to all devices in a target group for a
    job."""


class SchedulingConfigDict(TypedDict):
    start_time: NotRequired[str]
    end_time: NotRequired[str]
    end_behavior: NotRequired[EndBehaviorOrStr]
    maintenance_windows: NotRequired[list[MaintenanceWindowDict]]
