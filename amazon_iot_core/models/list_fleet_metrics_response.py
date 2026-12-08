from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .fleet_metric_name_and_arn import FleetMetricNameAndArn, FleetMetricNameAndArnDict


class ListFleetMetricsResponse(SdkBaseModel):
    fleet_metrics: Optional[list[FleetMetricNameAndArn]] = Field(default=UNSET, alias="fleetMetrics")
    """The list of fleet metrics objects."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results. Will not be returned if the operation has returned all results."""


class ListFleetMetricsResponseDict(TypedDict):
    fleet_metrics: NotRequired[list[FleetMetricNameAndArnDict]]
    next_token: NotRequired[str]
