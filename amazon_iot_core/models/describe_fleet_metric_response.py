from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .aggregation_type import AggregationType, AggregationTypeDict
from .enums.unit import UnitOrStr


class DescribeFleetMetricResponse(SdkBaseModel):
    metric_name: Optional[str] = Field(default=UNSET, alias="metricName")
    """The name of the fleet metric to describe."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The search query string."""

    aggregation_type: Optional[AggregationType] = Field(default=UNSET, alias="aggregationType")
    period: Optional[int] = UNSET
    """The time in seconds between fleet metric emissions. Range [60(1 min), 86400(1 day)] and must be multiple of
    60."""

    aggregation_field: Optional[str] = Field(default=UNSET, alias="aggregationField")
    """The field to aggregate."""

    description: Optional[str] = UNSET
    """The fleet metric description."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The query version."""

    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index to search."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date when the fleet metric is created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date when the fleet metric is last modified."""

    unit: Optional[UnitOrStr] = UNSET
    """Used to support unit transformation such as milliseconds to seconds. The unit must be supported by CW metric."""

    version: Optional[int] = UNSET
    """The version of the fleet metric."""

    metric_arn: Optional[str] = Field(default=UNSET, alias="metricArn")
    """The ARN of the fleet metric to describe."""


class DescribeFleetMetricResponseDict(TypedDict):
    metric_name: NotRequired[str]
    query_string: NotRequired[str]
    aggregation_type: NotRequired[AggregationTypeDict]
    period: NotRequired[int]
    aggregation_field: NotRequired[str]
    description: NotRequired[str]
    query_version: NotRequired[str]
    index_name: NotRequired[str]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
    unit: NotRequired[UnitOrStr]
    version: NotRequired[int]
    metric_arn: NotRequired[str]
