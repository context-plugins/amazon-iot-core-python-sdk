from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .behavior_criteria import BehaviorCriteria, BehaviorCriteriaDict
from .metric_dimension import MetricDimension, MetricDimensionDict


class Behavior(SdkBaseModel):
    name: str
    """The name you've given to the behavior."""

    metric: Optional[str] = UNSET
    """What is measured by the behavior."""

    metric_dimension: Optional[MetricDimension] = Field(default=UNSET, alias="metricDimension")
    criteria: Optional[BehaviorCriteria] = UNSET
    suppress_alerts: Optional[bool] = Field(default=UNSET, alias="suppressAlerts")
    """Suppresses alerts."""

    export_metric: Optional[bool] = Field(default=UNSET, alias="exportMetric")
    """Value indicates exporting metrics related to the behavior when it is true."""


class BehaviorDict(TypedDict):
    name: str
    metric: NotRequired[str]
    metric_dimension: NotRequired[MetricDimensionDict]
    criteria: NotRequired[BehaviorCriteriaDict]
    suppress_alerts: NotRequired[bool]
    export_metric: NotRequired[bool]
