from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .put_asset_property_value_entry import PutAssetPropertyValueEntry, PutAssetPropertyValueEntryDict


class IotSiteWiseAction(SdkBaseModel):
    put_asset_property_value_entries: list[PutAssetPropertyValueEntry] = Field(alias="putAssetPropertyValueEntries")
    """A list of asset property value entries."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the role that grants IoT permission to send an asset property value to IoT SiteWise. ("Action":
    "iotsitewise:BatchPutAssetPropertyValue"). The trust policy can restrict access to specific asset hierarchy
    paths."""


class IotSiteWiseActionDict(TypedDict):
    put_asset_property_value_entries: list[PutAssetPropertyValueEntryDict]
    role_arn: str
