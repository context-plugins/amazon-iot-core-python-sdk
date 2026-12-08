from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCustomMetricsResponse(SdkBaseModel):
    metric_names: Optional[list[str]] = Field(default=UNSET, alias="metricNames")
    """The name of the custom metric."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that can be used to retrieve the next set of results, or null if there are no additional results."""


class ListCustomMetricsResponseDict(TypedDict):
    metric_names: NotRequired[list[str]]
    next_token: NotRequired[str]
