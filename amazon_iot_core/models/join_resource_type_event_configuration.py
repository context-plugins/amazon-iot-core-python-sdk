from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_join_resource_type_event_configuration import (
    LoRaWanJoinResourceTypeEventConfiguration,
    LoRaWanJoinResourceTypeEventConfigurationDict,
)


class JoinResourceTypeEventConfiguration(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanJoinResourceTypeEventConfiguration] = Field(default=UNSET, alias="LoRaWAN")


class JoinResourceTypeEventConfigurationDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanJoinResourceTypeEventConfigurationDict]
