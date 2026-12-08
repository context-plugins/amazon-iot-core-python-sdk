from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Statistics(SdkBaseModel):
    count: Optional[int] = UNSET
    """The count of things that match the query string criteria and contain a valid aggregation field value."""

    average: Optional[float] = UNSET
    """The average of the aggregated field values."""

    sum: Optional[float] = UNSET
    """The sum of the aggregated field values."""

    minimum: Optional[float] = UNSET
    """The minimum aggregated field value."""

    maximum: Optional[float] = UNSET
    """The maximum aggregated field value."""

    sum_of_squares: Optional[float] = Field(default=UNSET, alias="sumOfSquares")
    """The sum of the squares of the aggregated field values."""

    variance: Optional[float] = UNSET
    """The variance of the aggregated field values."""

    std_deviation: Optional[float] = Field(default=UNSET, alias="stdDeviation")
    """The standard deviation of the aggregated field values."""


class StatisticsDict(TypedDict):
    count: NotRequired[int]
    average: NotRequired[float]
    sum: NotRequired[float]
    minimum: NotRequired[float]
    maximum: NotRequired[float]
    sum_of_squares: NotRequired[float]
    variance: NotRequired[float]
    std_deviation: NotRequired[float]
