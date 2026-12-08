from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .summary_metric_query_result import SummaryMetricQueryResult, SummaryMetricQueryResultDict


class GetMetricsResponse(SdkBaseModel):
    summary_metric_query_results: Optional[list[SummaryMetricQueryResult]] = Field(
        default=UNSET, alias="SummaryMetricQueryResults"
    )
    """The list of summary metrics that were retrieved."""


class GetMetricsResponseDict(TypedDict):
    summary_metric_query_results: NotRequired[list[SummaryMetricQueryResultDict]]
