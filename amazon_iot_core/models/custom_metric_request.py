from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_type_custom_metric_request import MetricTypeCustomMetricRequestOrStr
from .tag_model import TagModel, TagModelDict


class CustomMetricRequest(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The friendly name in the console for the custom metric. This name doesn't have to be unique. Don't use this name
    as the metric identifier in the device metric report. You can update the friendly name after you define it."""

    metric_type: MetricTypeCustomMetricRequestOrStr = Field(alias="metricType")
    """The type of the custom metric. The type number only takes a single metric value as an input, but when you submit
    the metrics value in the DeviceMetrics report, you must pass it as an array with a single value."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the custom metric."""

    client_request_token: str = Field(alias="clientRequestToken")
    """Each custom metric must have a unique client request token. If you try to create a new custom metric that already
    exists with a different token, an exception occurs. If you omit this value, Amazon Web Services SDKs will
    automatically generate a unique client request."""


class CustomMetricRequestDict(TypedDict):
    display_name: NotRequired[str]
    metric_type: MetricTypeCustomMetricRequestOrStr
    tags: NotRequired[list[TagModelDict]]
    client_request_token: str
