from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.metric_type import MetricTypeOrStr


class DescribeCustomMetricResponse(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    """The name of the custom metric."""

    metric_arn: Optional[str] = Field(default=UNSET, alias="metricArn")
    """The Amazon Resource Number (ARN) of the custom metric."""

    metric_type: Optional[MetricTypeOrStr] = Field(default=UNSET, alias="metricType")
    """The type of the custom metric. The type number only takes a single metric value as an input, but while submitting
    the metrics value in the DeviceMetrics report, it must be passed as an array with a single value."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Field represents a friendly name in the console for the custom metric; doesn't have to be unique. Don't use this
    name as the metric identifier in the device metric report. Can be updated."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The creation date of the custom metric in milliseconds since epoch."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The time the custom metric was last modified in milliseconds since epoch."""


class DescribeCustomMetricResponseDict(TypedDict):
    metric_name: NotRequired[str]
    metric_arn: NotRequired[str]
    metric_type: NotRequired[MetricTypeOrStr]
    display_name: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
