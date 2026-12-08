from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFleetMetricResponse(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    """The name of the fleet metric to create."""

    metric_arn: Optional[str] = Field(default=UNSET, alias="metricArn")
    """The Amazon Resource Name (ARN) of the new fleet metric."""


class CreateFleetMetricResponseDict(TypedDict):
    metric_name: NotRequired[str]
    metric_arn: NotRequired[str]
