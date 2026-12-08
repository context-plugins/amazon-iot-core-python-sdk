from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .thing_group_indexing_configuration import ThingGroupIndexingConfiguration, ThingGroupIndexingConfigurationDict
from .thing_indexing_configuration import ThingIndexingConfiguration, ThingIndexingConfigurationDict


class GetIndexingConfigurationResponse(SdkBaseModel):
    thing_indexing_configuration: Optional[ThingIndexingConfiguration] = Field(
        default=UNSET, alias="thingIndexingConfiguration"
    )
    thing_group_indexing_configuration: Optional[ThingGroupIndexingConfiguration] = Field(
        default=UNSET, alias="thingGroupIndexingConfiguration"
    )


class GetIndexingConfigurationResponseDict(TypedDict):
    thing_indexing_configuration: NotRequired[ThingIndexingConfigurationDict]
    thing_group_indexing_configuration: NotRequired[ThingGroupIndexingConfigurationDict]
