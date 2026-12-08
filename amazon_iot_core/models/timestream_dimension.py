from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimestreamDimension(SdkBaseModel):
    name: str
    """The metadata dimension name. This is the name of the column in the Amazon Timestream database table record.
    Dimensions cannot be named: measure_name, measure_value, or time. These names are reserved. Dimension names cannot
    start with ts_ or measure_value and they cannot contain the colon (:) character."""

    value: str
    """The value to write in this column of the database record."""


class TimestreamDimensionDict(TypedDict):
    name: str
    value: str
