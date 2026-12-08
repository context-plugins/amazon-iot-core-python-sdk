from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .summary_metric_configuration import SummaryMetricConfiguration, SummaryMetricConfigurationDict


class GetMetricConfigurationResponse(SdkBaseModel):
    summary_metric: Optional[SummaryMetricConfiguration] = Field(default=UNSET, alias="SummaryMetric")


class GetMetricConfigurationResponseDict(TypedDict):
    summary_metric: NotRequired[SummaryMetricConfigurationDict]
