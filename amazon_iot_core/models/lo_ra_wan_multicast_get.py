from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .default_session_parameters_multicast import (
    DefaultSessionParametersMulticast,
    DefaultSessionParametersMulticastDict,
)
from .enums.dl_class import DlClassOrStr
from .enums.rf_region import RfRegionOrStr
from .participating_gateways_multicast import ParticipatingGatewaysMulticast, ParticipatingGatewaysMulticastDict


class LoRaWanMulticastGet(SdkBaseModel):
    rf_region: Optional[RfRegionOrStr] = Field(default=UNSET, alias="RfRegion")
    dl_class: Optional[DlClassOrStr] = Field(default=UNSET, alias="DlClass")
    number_of_devices_requested: Optional[int] = Field(default=UNSET, alias="NumberOfDevicesRequested")
    number_of_devices_in_group: Optional[int] = Field(default=UNSET, alias="NumberOfDevicesInGroup")
    participating_gateways: Optional[ParticipatingGatewaysMulticast] = Field(
        default=UNSET, alias="ParticipatingGateways"
    )
    default_session_parameters: Optional[DefaultSessionParametersMulticast] = Field(
        default=UNSET, alias="DefaultSessionParameters"
    )


class LoRaWanMulticastGetDict(TypedDict):
    rf_region: NotRequired[RfRegionOrStr]
    dl_class: NotRequired[DlClassOrStr]
    number_of_devices_requested: NotRequired[int]
    number_of_devices_in_group: NotRequired[int]
    participating_gateways: NotRequired[ParticipatingGatewaysMulticastDict]
    default_session_parameters: NotRequired[DefaultSessionParametersMulticastDict]
