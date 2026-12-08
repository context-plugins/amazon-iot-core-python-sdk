from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LocationTimestamp(SdkBaseModel):
    value: str
    """An expression that returns a long epoch time value."""

    unit: Optional[str] = UNSET
    """The precision of the timestamp value that results from the expression described in value. Valid values: SECONDS |
    MILLISECONDS | MICROSECONDS | NANOSECONDS. The default is MILLISECONDS."""


class LocationTimestampDict(TypedDict):
    value: str
    unit: NotRequired[str]
