from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sidewalk_resource_type_event_configuration import (
    SidewalkResourceTypeEventConfiguration,
    SidewalkResourceTypeEventConfigurationDict,
)


class DeviceRegistrationStateResourceTypeEventConfiguration(SdkBaseModel):
    sidewalk: Optional[SidewalkResourceTypeEventConfiguration] = Field(default=UNSET, alias="Sidewalk")


class DeviceRegistrationStateResourceTypeEventConfigurationDict(TypedDict):
    sidewalk: NotRequired[SidewalkResourceTypeEventConfigurationDict]
