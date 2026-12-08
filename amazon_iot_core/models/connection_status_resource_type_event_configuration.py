from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_connection_status_resource_type_event_configuration import (
    LoRaWanConnectionStatusResourceTypeEventConfiguration,
    LoRaWanConnectionStatusResourceTypeEventConfigurationDict,
)


class ConnectionStatusResourceTypeEventConfiguration(SdkBaseModel):
    lo_ra_wan: Optional[LoRaWanConnectionStatusResourceTypeEventConfiguration] = Field(default=UNSET, alias="LoRaWAN")


class ConnectionStatusResourceTypeEventConfigurationDict(TypedDict):
    lo_ra_wan: NotRequired[LoRaWanConnectionStatusResourceTypeEventConfigurationDict]
