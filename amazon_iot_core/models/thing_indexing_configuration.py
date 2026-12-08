from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.device_defender_indexing_mode import DeviceDefenderIndexingModeOrStr
from .enums.named_shadow_indexing_mode import NamedShadowIndexingModeOrStr
from .enums.thing_connectivity_indexing_mode import ThingConnectivityIndexingModeOrStr
from .enums.thing_indexing_mode import ThingIndexingModeOrStr
from .field_model import FieldModel, FieldModelDict
from .indexing_filter import IndexingFilter, IndexingFilterDict


class ThingIndexingConfiguration(SdkBaseModel):
    thing_indexing_mode: ThingIndexingModeOrStr = Field(alias="thingIndexingMode")
    """Thing indexing mode. Valid values are: REGISTRY – Your thing index contains registry data only.
    REGISTRY_AND_SHADOW - Your thing index contains registry and shadow data. OFF - Thing indexing is disabled."""

    thing_connectivity_indexing_mode: Optional[ThingConnectivityIndexingModeOrStr] = Field(
        default=UNSET, alias="thingConnectivityIndexingMode"
    )
    """Thing connectivity indexing mode. Valid values are: STATUS – Your thing index contains connectivity status. To
    enable thing connectivity indexing, thingIndexMode must not be set to OFF. OFF - Thing connectivity status indexing
    is disabled."""

    device_defender_indexing_mode: Optional[DeviceDefenderIndexingModeOrStr] = Field(
        default=UNSET, alias="deviceDefenderIndexingMode"
    )
    """Device Defender indexing mode. Valid values are: VIOLATIONS – Your thing index contains Device Defender
    violations. To enable Device Defender indexing, deviceDefenderIndexingMode must not be set to OFF. OFF - Device
    Defender indexing is disabled. For more information about Device Defender violations, see Device Defender Detect."""

    named_shadow_indexing_mode: Optional[NamedShadowIndexingModeOrStr] = Field(
        default=UNSET, alias="namedShadowIndexingMode"
    )
    """Named shadow indexing mode. Valid values are: ON – Your thing index contains named shadow. To enable thing named
    shadow indexing, namedShadowIndexingMode must not be set to OFF. OFF - Named shadow indexing is disabled. For more
    information about Shadows, see IoT Device Shadow service."""

    managed_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="managedFields")
    """Contains fields that are indexed and whose types are already known by the Fleet Indexing service. This is an
    optional field. For more information, see Managed fields in the Amazon Web Services IoT Core Developer Guide. You
    can't modify managed fields by updating fleet indexing configuration."""

    custom_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="customFields")
    """Contains custom field names and their data type."""

    filter: Optional[IndexingFilter] = UNSET


class ThingIndexingConfigurationDict(TypedDict):
    thing_indexing_mode: ThingIndexingModeOrStr
    thing_connectivity_indexing_mode: NotRequired[ThingConnectivityIndexingModeOrStr]
    device_defender_indexing_mode: NotRequired[DeviceDefenderIndexingModeOrStr]
    named_shadow_indexing_mode: NotRequired[NamedShadowIndexingModeOrStr]
    managed_fields: NotRequired[list[FieldModelDict]]
    custom_fields: NotRequired[list[FieldModelDict]]
    filter: NotRequired[IndexingFilterDict]
