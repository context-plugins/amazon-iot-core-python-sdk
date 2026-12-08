from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_property_timestamp import AssetPropertyTimestamp, AssetPropertyTimestampDict
from .asset_property_variant import AssetPropertyVariant, AssetPropertyVariantDict


class AssetPropertyValue(SdkBaseModel):
    value: AssetPropertyVariant
    """Exactly one member is set."""

    timestamp: AssetPropertyTimestamp
    quality: Optional[str] = UNSET
    """Optional. A string that describes the quality of the value. Accepts substitution templates. Must be GOOD, BAD, or
    UNCERTAIN."""


class AssetPropertyValueDict(TypedDict):
    value: AssetPropertyVariantDict
    timestamp: AssetPropertyTimestampDict
    quality: NotRequired[str]
