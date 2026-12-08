from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class ViolationEventOccurrenceRange(SdkBaseModel):
    start_time: RFC3339DateTime = Field(alias="startTime")
    """The start date and time of a time period in which violation events occurred."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The end date and time of a time period in which violation events occurred."""


class ViolationEventOccurrenceRangeDict(TypedDict):
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
