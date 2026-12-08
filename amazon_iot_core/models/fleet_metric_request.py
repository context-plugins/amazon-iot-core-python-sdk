from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aggregation_type import AggregationType, AggregationTypeDict
from .enums.unit_fleet_metric_request import UnitFleetMetricRequestOrStr
from .tag_model import TagModel, TagModelDict


class FleetMetricRequest(SdkBaseModel):
    query_string: str = Field(alias="queryString")
    """The search query string."""

    aggregation_type: AggregationType = Field(alias="aggregationType")
    period: int
    """The time in seconds between fleet metric emissions. Range [60(1 min), 86400(1 day)] and must be multiple of
    60."""

    aggregation_field: str = Field(alias="aggregationField")
    """The field to aggregate."""

    description: Optional[str] = UNSET
    """The fleet metric description."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The query version."""

    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index to search."""

    unit: Optional[UnitFleetMetricRequestOrStr] = UNSET
    """Used to support unit transformation such as milliseconds to seconds. The unit must be supported by CW metric.
    Default to null."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata, which can be used to manage the fleet metric."""


class FleetMetricRequestDict(TypedDict):
    query_string: str
    aggregation_type: AggregationTypeDict
    period: int
    aggregation_field: str
    description: NotRequired[str]
    query_version: NotRequired[str]
    index_name: NotRequired[str]
    unit: NotRequired[UnitFleetMetricRequestOrStr]
    tags: NotRequired[list[TagModelDict]]
