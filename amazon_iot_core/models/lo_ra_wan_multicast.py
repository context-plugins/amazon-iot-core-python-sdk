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


class LoRaWanMulticast(SdkBaseModel):
    rf_region: Optional[RfRegionOrStr] = Field(default=UNSET, alias="RfRegion")
    dl_class: Optional[DlClassOrStr] = Field(default=UNSET, alias="DlClass")
    participating_gateways: Optional[ParticipatingGatewaysMulticast] = Field(
        default=UNSET, alias="ParticipatingGateways"
    )
    default_session_parameters: Optional[DefaultSessionParametersMulticast] = Field(
        default=UNSET, alias="DefaultSessionParameters"
    )


class LoRaWanMulticastDict(TypedDict):
    rf_region: NotRequired[RfRegionOrStr]
    dl_class: NotRequired[DlClassOrStr]
    participating_gateways: NotRequired[ParticipatingGatewaysMulticastDict]
    default_session_parameters: NotRequired[DefaultSessionParametersMulticastDict]
