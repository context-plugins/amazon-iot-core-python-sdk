from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_summary_metric_configuration import StatusSummaryMetricConfigurationOrStr


class SummaryMetricConfiguration(SdkBaseModel):
    status: Optional[StatusSummaryMetricConfigurationOrStr] = Field(default=UNSET, alias="Status")
    """The status of the configuration of summary metrics."""


class SummaryMetricConfigurationDict(TypedDict):
    status: NotRequired[StatusSummaryMetricConfigurationOrStr]
