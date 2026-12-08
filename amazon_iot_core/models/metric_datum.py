from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .metric_value import MetricValue, MetricValueDict


class MetricDatum(SdkBaseModel):
    timestamp: Optional[RFC3339DateTime] = UNSET
    """The time the metric value was reported."""

    value: Optional[MetricValue] = UNSET


class MetricDatumDict(TypedDict):
    timestamp: NotRequired[RFC3339DateTime]
    value: NotRequired[MetricValueDict]
