from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .thing_group_properties import ThingGroupProperties, ThingGroupPropertiesDict


class DynamicThingGroupsRequest(SdkBaseModel):
    thing_group_properties: Optional[ThingGroupProperties] = Field(default=UNSET, alias="thingGroupProperties")
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The dynamic thing group index name. Currently one index is supported: AWS_Things."""

    query_string: str = Field(alias="queryString")
    """The dynamic thing group search query string. See Query Syntax for information about query string syntax."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The dynamic thing group query version. Currently one query version is supported: "2017-09-30". If not specified,
    the query version defaults to this value."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata which can be used to manage the dynamic thing group."""


class DynamicThingGroupsRequestDict(TypedDict):
    thing_group_properties: NotRequired[ThingGroupPropertiesDict]
    index_name: NotRequired[str]
    query_string: str
    query_version: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
