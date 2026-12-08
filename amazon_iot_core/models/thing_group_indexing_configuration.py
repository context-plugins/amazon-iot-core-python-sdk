from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.thing_group_indexing_mode import ThingGroupIndexingModeOrStr
from .field_model import FieldModel, FieldModelDict


class ThingGroupIndexingConfiguration(SdkBaseModel):
    thing_group_indexing_mode: ThingGroupIndexingModeOrStr = Field(alias="thingGroupIndexingMode")
    """Thing group indexing mode."""

    managed_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="managedFields")
    """Contains fields that are indexed and whose types are already known by the Fleet Indexing service. This is an
    optional field. For more information, see Managed fields in the Amazon Web Services IoT Core Developer Guide. You
    can't modify managed fields by updating fleet indexing configuration."""

    custom_fields: Optional[list[FieldModel]] = Field(default=UNSET, alias="customFields")
    """A list of thing group fields to index. This list cannot contain any managed fields. Use the
    GetIndexingConfiguration API to get a list of managed fields. Contains custom field names and their data type."""


class ThingGroupIndexingConfigurationDict(TypedDict):
    thing_group_indexing_mode: ThingGroupIndexingModeOrStr
    managed_fields: NotRequired[list[FieldModelDict]]
    custom_fields: NotRequired[list[FieldModelDict]]
