from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndicesStatisticsRequest(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index to search. The default value is AWS_Things."""

    query_string: str = Field(alias="queryString")
    """The query used to search. You can specify "*" for the query string to get the count of all indexed things in your
    Amazon Web Services account."""

    aggregation_field: Optional[str] = Field(default=UNSET, alias="aggregationField")
    """The aggregation field name."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The version of the query used to search."""


class IndicesStatisticsRequestDict(TypedDict):
    index_name: NotRequired[str]
    query_string: str
    aggregation_field: NotRequired[str]
    query_version: NotRequired[str]
