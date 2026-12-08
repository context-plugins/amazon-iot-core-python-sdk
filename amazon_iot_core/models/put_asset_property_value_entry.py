from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_property_value import AssetPropertyValue, AssetPropertyValueDict


class PutAssetPropertyValueEntry(SdkBaseModel):
    entry_id: Optional[str] = Field(default=UNSET, alias="entryId")
    """Optional. A unique identifier for this entry that you can define to better track which message caused an error in
    case of failure. Accepts substitution templates. Defaults to a new UUID."""

    asset_id: Optional[str] = Field(default=UNSET, alias="assetId")
    """The ID of the IoT SiteWise asset. You must specify either a propertyAlias or both an aliasId and a propertyId.
    Accepts substitution templates."""

    property_id: Optional[str] = Field(default=UNSET, alias="propertyId")
    """The ID of the asset's property. You must specify either a propertyAlias or both an aliasId and a propertyId.
    Accepts substitution templates."""

    property_alias: Optional[str] = Field(default=UNSET, alias="propertyAlias")
    """The name of the property alias associated with your asset property. You must specify either a propertyAlias or
    both an aliasId and a propertyId. Accepts substitution templates."""

    property_values: list[AssetPropertyValue] = Field(alias="propertyValues")
    """A list of property values to insert that each contain timestamp, quality, and value (TQV) information."""


class PutAssetPropertyValueEntryDict(TypedDict):
    entry_id: NotRequired[str]
    asset_id: NotRequired[str]
    property_id: NotRequired[str]
    property_alias: NotRequired[str]
    property_values: list[AssetPropertyValueDict]
