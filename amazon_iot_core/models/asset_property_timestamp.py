from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssetPropertyTimestamp(SdkBaseModel):
    time_in_seconds: str = Field(alias="timeInSeconds")
    """A string that contains the time in seconds since epoch. Accepts substitution templates."""

    offset_in_nanos: Optional[str] = Field(default=UNSET, alias="offsetInNanos")
    """Optional. A string that contains the nanosecond time offset. Accepts substitution templates."""


class AssetPropertyTimestampDict(TypedDict):
    time_in_seconds: str
    offset_in_nanos: NotRequired[str]
