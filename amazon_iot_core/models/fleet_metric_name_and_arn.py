from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FleetMetricNameAndArn(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    """The fleet metric name."""

    metric_arn: Optional[str] = Field(default=UNSET, alias="metricArn")
    """The fleet metric ARN."""


class FleetMetricNameAndArnDict(TypedDict):
    metric_name: NotRequired[str]
    metric_arn: NotRequired[str]
