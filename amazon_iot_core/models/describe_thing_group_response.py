from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_io_t_thing_groups_api import StatusAwsIoTThingGroupsApiOrStr
from .thing_group_metadata import ThingGroupMetadata, ThingGroupMetadataDict
from .thing_group_properties import ThingGroupProperties, ThingGroupPropertiesDict


class DescribeThingGroupResponse(SdkBaseModel):
    thing_group_name: Optional[str] = Field(default=UNSET, alias="thingGroupName")
    """The name of the thing group."""

    thing_group_id: Optional[str] = Field(default=UNSET, alias="thingGroupId")
    """The thing group ID."""

    thing_group_arn: Optional[str] = Field(default=UNSET, alias="thingGroupArn")
    """The thing group ARN."""

    version: Optional[int] = UNSET
    """The version of the thing group."""

    thing_group_properties: Optional[ThingGroupProperties] = Field(default=UNSET, alias="thingGroupProperties")
    thing_group_metadata: Optional[ThingGroupMetadata] = Field(default=UNSET, alias="thingGroupMetadata")
    index_name: Optional[str] = Field(default=UNSET, alias="indexName")
    """The dynamic thing group index name."""

    query_string: Optional[str] = Field(default=UNSET, alias="queryString")
    """The dynamic thing group search query string."""

    query_version: Optional[str] = Field(default=UNSET, alias="queryVersion")
    """The dynamic thing group query version."""

    status: Optional[StatusAwsIoTThingGroupsApiOrStr] = UNSET
    """The dynamic thing group status."""


class DescribeThingGroupResponseDict(TypedDict):
    thing_group_name: NotRequired[str]
    thing_group_id: NotRequired[str]
    thing_group_arn: NotRequired[str]
    version: NotRequired[int]
    thing_group_properties: NotRequired[ThingGroupPropertiesDict]
    thing_group_metadata: NotRequired[ThingGroupMetadataDict]
    index_name: NotRequired[str]
    query_string: NotRequired[str]
    query_version: NotRequired[str]
    status: NotRequired[StatusAwsIoTThingGroupsApiOrStr]
