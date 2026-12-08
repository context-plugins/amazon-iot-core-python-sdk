from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dimension import Dimension, DimensionDict
from .enums.aggregation_period_summary_metric_query import AggregationPeriodSummaryMetricQueryOrStr
from .enums.metric_name_summary_metric_query import MetricNameSummaryMetricQueryOrStr


class SummaryMetricQuery(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The id of the summary metric query."""

    metric_name: Optional[MetricNameSummaryMetricQueryOrStr] = Field(default=UNSET, alias="MetricName")
    """The name of the metric."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions of the summary metric."""

    aggregation_period: Optional[AggregationPeriodSummaryMetricQueryOrStr] = Field(
        default=UNSET, alias="AggregationPeriod"
    )
    """The aggregation period of the summary metric."""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimestamp")
    """The start timestamp for the summary metric query."""

    end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTimestamp")
    """The end timestamp for the summary metric query."""


class SummaryMetricQueryDict(TypedDict):
    query_id: NotRequired[str]
    metric_name: NotRequired[MetricNameSummaryMetricQueryOrStr]
    dimensions: NotRequired[list[DimensionDict]]
    aggregation_period: NotRequired[AggregationPeriodSummaryMetricQueryOrStr]
    start_timestamp: NotRequired[RFC3339DateTime]
    end_timestamp: NotRequired[RFC3339DateTime]
