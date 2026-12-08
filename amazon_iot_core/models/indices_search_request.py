from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IndicesSearchRequest(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The search index name."""

    query_string: str = Field(alias="queryString")
    """The search query string. For more information about the search query syntax, see Query syntax."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token used to get the next set of results, or null if there are no additional results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return per page at one time. This maximum number cannot exceed 100. The response
    might contain fewer results but will never contain more. You can use nextToken to retrieve the next set of results
    until nextToken returns NULL."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The query version."""


class IndicesSearchRequestDict(TypedDict):
    index_name: NotRequired[str]
    query_string: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    query_version: NotRequired[str]
