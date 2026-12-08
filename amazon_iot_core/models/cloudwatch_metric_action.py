from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudwatchMetricAction(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The IAM role that allows access to the CloudWatch metric."""

    metric_namespace: str = Field(alias="metricNamespace")
    """The CloudWatch metric namespace name."""

    metric_name: str = Field(alias="metricName")
    """The CloudWatch metric name."""

    metric_value: str = Field(alias="metricValue")
    """The CloudWatch metric value."""

    metric_unit: str = Field(alias="metricUnit")
    """The metric unit supported by CloudWatch."""

    metric_timestamp: Optional[str] = Field(default=UNSET, alias="metricTimestamp")
    """An optional Unix timestamp."""


class CloudwatchMetricActionDict(TypedDict):
    role_arn: str
    metric_namespace: str
    metric_name: str
    metric_value: str
    metric_unit: str
    metric_timestamp: NotRequired[str]
