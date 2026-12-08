from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_group_properties import ThingGroupProperties, ThingGroupPropertiesDict


class DynamicThingGroupsRequestUpdateDynamicThingGroup(SdkBaseModel):
    thing_group_properties: ThingGroupProperties = Field(alias="thingGroupProperties")
    expected_version: Optional[int] = Field(default=UNSET, alias="expectedVersion")
    """The expected version of the dynamic thing group to update."""

    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The dynamic thing group index to update. Currently one index is supported: AWS_Things."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The dynamic thing group search query string to update."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The dynamic thing group query version to update. Currently one query version is supported: "2017-09-30". If not
    specified, the query version defaults to this value."""


class DynamicThingGroupsRequestUpdateDynamicThingGroupDict(TypedDict):
    thing_group_properties: ThingGroupPropertiesDict
    expected_version: NotRequired[int]
    index_name: NotRequired[str]
    query_string: NotRequired[str]
    query_version: NotRequired[str]
