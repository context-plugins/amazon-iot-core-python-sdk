from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateCustomMetricResponse(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    """The name of the custom metric to be used in the metric report."""

    metric_arn: Optional[str] = Field(default=UNSET, alias="metricArn")
    """The Amazon Resource Number (ARN) of the custom metric. For example,
    arn:aws-partition:iot:region:accountId:custommetric/metricName"""


class CreateCustomMetricResponseDict(TypedDict):
    metric_name: NotRequired[str]
    metric_arn: NotRequired[str]
