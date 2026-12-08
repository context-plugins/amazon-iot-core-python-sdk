from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CustomMetricRequestUpdateCustomMetric(SdkBaseModel):
    display_name: str = Field(alias="displayName")
    """Field represents a friendly name in the console for the custom metric, it doesn't have to be unique. Don't use
    this name as the metric identifier in the device metric report. Can be updated."""


class CustomMetricRequestUpdateCustomMetricDict(TypedDict):
    display_name: str
