from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .summary_metric_query import SummaryMetricQuery, SummaryMetricQueryDict


class MetricsRequest(SdkBaseModel):
    summary_metric_queries: Optional[list[SummaryMetricQuery]] = Field(default=UNSET, alias="SummaryMetricQueries")
    """The list of queries to retrieve the summary metrics."""


class MetricsRequestDict(TypedDict):
    summary_metric_queries: NotRequired[list[SummaryMetricQueryDict]]
