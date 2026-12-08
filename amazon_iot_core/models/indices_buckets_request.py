from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .buckets_aggregation_type import BucketsAggregationType, BucketsAggregationTypeDict


class IndicesBucketsRequest(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index to search."""

    query_string: str = Field(alias="queryString")
    """The search query string."""

    aggregation_field: str = Field(alias="aggregationField")
    """The aggregation field."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The version of the query."""

    buckets_aggregation_type: BucketsAggregationType = Field(alias="bucketsAggregationType")


class IndicesBucketsRequestDict(TypedDict):
    index_name: NotRequired[str]
    query_string: str
    aggregation_field: str
    query_version: NotRequired[str]
    buckets_aggregation_type: BucketsAggregationTypeDict
