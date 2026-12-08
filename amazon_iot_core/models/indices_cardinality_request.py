from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndicesCardinalityRequest(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The name of the index to search."""

    query_string: str = Field(alias="queryString")
    """The search query string."""

    aggregation_field: Optional[str] = Field(default=UNSET, alias="aggregationField")
    """The field to aggregate."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The query version."""


class IndicesCardinalityRequestDict(TypedDict):
    index_name: NotRequired[str]
    query_string: str
    aggregation_field: NotRequired[str]
    query_version: NotRequired[str]
