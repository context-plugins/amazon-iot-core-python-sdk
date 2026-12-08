from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dimension import Dimension, DimensionDict
from .enums.aggregation_period import AggregationPeriodOrStr
from .enums.metric_name import MetricNameOrStr
from .enums.query_status import QueryStatusOrStr
from .metric_query_value import MetricQueryValue, MetricQueryValueDict


class SummaryMetricQueryResult(SdkBaseModel):
    query_id: Optional[str] = Field(default=UNSET, alias="QueryId")
    """The ID of the summary metric results query operation."""

    query_status: Optional[QueryStatusOrStr] = Field(default=UNSET, alias="QueryStatus")
    """The status of the summary metric query result."""

    error: Optional[str] = Field(default=UNSET, alias="Error")
    """The error message for the summary metric query result."""

    metric_name: Optional[MetricNameOrStr] = Field(default=UNSET, alias="MetricName")
    """The name of the summary metric query result."""

    dimensions: Optional[list[Dimension]] = Field(default=UNSET, alias="Dimensions")
    """The dimensions of the metric."""

    aggregation_period: Optional[AggregationPeriodOrStr] = Field(default=UNSET, alias="AggregationPeriod")
    """The aggregation period of the metric."""

    start_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTimestamp")
    """The start timestamp for the summary metric query."""

    end_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTimestamp")
    """The end timestamp for the summary metric query."""

    timestamps: Optional[list[RFC3339DateTime]] = Field(default=UNSET, alias="Timestamps")
    """The timestamp of each aggregation result."""

    values: Optional[list[MetricQueryValue]] = Field(default=UNSET, alias="Values")
    """The list of aggregated summary metric query results."""

    unit: Optional[str] = Field(default=UNSET, alias="Unit")
    """The units of measurement to be used for interpreting the aggregation result."""


class SummaryMetricQueryResultDict(TypedDict):
    query_id: NotRequired[str]
    query_status: NotRequired[QueryStatusOrStr]
    error: NotRequired[str]
    metric_name: NotRequired[MetricNameOrStr]
    dimensions: NotRequired[list[DimensionDict]]
    aggregation_period: NotRequired[AggregationPeriodOrStr]
    start_timestamp: NotRequired[RFC3339DateTime]
    end_timestamp: NotRequired[RFC3339DateTime]
    timestamps: NotRequired[list[RFC3339DateTime]]
    values: NotRequired[list[MetricQueryValueDict]]
    unit: NotRequired[str]
