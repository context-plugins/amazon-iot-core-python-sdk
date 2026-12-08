from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricQueryValue(SdkBaseModel):
    min: Optional[float] = Field(default=UNSET, alias="Min")
    """The minimum of the values of all data points collected during the aggregation period."""

    max: Optional[float] = Field(default=UNSET, alias="Max")
    """The maximum of the values of all the data points collected during the aggregation period."""

    sum: Optional[float] = Field(default=UNSET, alias="Sum")
    """The sum of the values of all data points collected during the aggregation period."""

    avg: Optional[float] = Field(default=UNSET, alias="Avg")
    """The average of the values of all data points collected during the aggregation period."""

    std: Optional[float] = Field(default=UNSET, alias="Std")
    """The standard deviation of the values of all data points collected during the aggregation period."""

    p90: Optional[float] = Field(default=UNSET, alias="P90")
    """The 90th percentile of the values of all data points collected during the aggregation period."""


class MetricQueryValueDict(TypedDict):
    min: NotRequired[float]
    max: NotRequired[float]
    sum: NotRequired[float]
    avg: NotRequired[float]
    std: NotRequired[float]
    p90: NotRequired[float]
