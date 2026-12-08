from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.index_status import IndexStatusOrStr


class DescribeIndexResponse(SdkBaseModel):
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The index name."""

    index_status: Optional[IndexStatusOrStr] = Field(default=UNSET, alias="indexStatus")
    """The index status."""

    schema_value: Optional[str] = Field(default=UNSET, alias="schema")
    """Contains a value that specifies the type of indexing performed. Valid values are: REGISTRY – Your thing index
    contains only registry data. REGISTRY_AND_SHADOW - Your thing index contains registry data and shadow data.
    REGISTRY_AND_CONNECTIVITY_STATUS - Your thing index contains registry data and thing connectivity status data.
    REGISTRY_AND_SHADOW_AND_CONNECTIVITY_STATUS - Your thing index contains registry data, shadow data, and thing
    connectivity status data. MULTI_INDEXING_MODE - Your thing index contains multiple data sources. For more
    information, see GetIndexingConfiguration."""


class DescribeIndexResponseDict(TypedDict):
    index_name: NotRequired[str]
    index_status: NotRequired[IndexStatusOrStr]
    schema_value: NotRequired[str]
