from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimestreamTimestamp(SdkBaseModel):
    value: str
    """An expression that returns a long epoch time value."""

    unit: str
    """The precision of the timestamp value that results from the expression described in value. Valid values: SECONDS |
    MILLISECONDS | MICROSECONDS | NANOSECONDS. The default is MILLISECONDS."""


class TimestreamTimestampDict(TypedDict):
    value: str
    unit: str
