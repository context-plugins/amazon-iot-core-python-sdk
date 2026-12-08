from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndicesPercentilesRequest(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index to search."""

    query_string: str = Field(alias="queryString")
    """The search query string."""

    aggregation_field: Optional[str] = Field(default=UNSET, alias="aggregationField")
    """The field to aggregate."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The query version."""

    percents: Optional[list[float]] = UNSET
    """The percentile groups returned."""


class IndicesPercentilesRequestDict(TypedDict):
    index_name: NotRequired[str]
    query_string: str
    aggregation_field: NotRequired[str]
    query_version: NotRequired[str]
    percents: NotRequired[list[float]]
