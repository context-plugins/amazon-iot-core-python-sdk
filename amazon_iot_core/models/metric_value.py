from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MetricValue(SdkBaseModel):
    count: Optional[int] = UNSET
    """If the comparisonOperator calls for a numeric value, use this to specify that numeric value to be compared with
    the metric."""

    cidrs: Optional[list[str]] = UNSET
    """If the comparisonOperator calls for a set of CIDRs, use this to specify that set to be compared with the
    metric."""

    ports: Optional[list[int]] = UNSET
    """If the comparisonOperator calls for a set of ports, use this to specify that set to be compared with the
    metric."""

    number: Optional[float] = UNSET
    """The numeral value of a metric."""

    numbers: Optional[list[float]] = UNSET
    """The numeral values of a metric."""

    strings: Optional[list[str]] = UNSET
    """The string values of a metric."""


class MetricValueDict(TypedDict):
    count: NotRequired[int]
    cidrs: NotRequired[list[str]]
    ports: NotRequired[list[int]]
    number: NotRequired[float]
    numbers: NotRequired[list[float]]
    strings: NotRequired[list[str]]
