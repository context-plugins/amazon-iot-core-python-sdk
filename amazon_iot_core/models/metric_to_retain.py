from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .metric_dimension import MetricDimension, MetricDimensionDict


class MetricToRetain(SdkBaseModel):
    metric: str
    """What is measured by the behavior."""

    metric_dimension: Optional[MetricDimension] = Field(default=UNSET, alias="metricDimension")
    export_metric: Optional[bool] = Field(default=UNSET, alias="exportMetric")
    """The value indicates exporting metrics related to the MetricToRetain when it's true."""


class MetricToRetainDict(TypedDict):
    metric: str
    metric_dimension: NotRequired[MetricDimensionDict]
    export_metric: NotRequired[bool]
