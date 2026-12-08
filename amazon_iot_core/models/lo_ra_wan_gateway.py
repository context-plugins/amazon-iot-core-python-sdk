from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .beaconing import Beaconing, BeaconingDict


class LoRaWanGateway(SdkBaseModel):
    gateway_eui: Optional[str] = Field(default=UNSET, alias="GatewayEui")
    """The gateway's EUI value."""

    rf_region: Optional[str] = Field(default=UNSET, alias="RfRegion")
    """The frequency band (RFRegion) value."""

    join_eui_filters: Optional[list[list[str]]] = Field(default=UNSET, alias="JoinEuiFilters")
    net_id_filters: Optional[list[str]] = Field(default=UNSET, alias="NetIdFilters")
    sub_bands: Optional[list[int]] = Field(default=UNSET, alias="SubBands")
    beaconing: Optional[Beaconing] = Field(default=UNSET, alias="Beaconing")
    max_eirp: Optional[float] = Field(default=UNSET, alias="MaxEirp")
    """The MaxEIRP value."""


class LoRaWanGatewayDict(TypedDict):
    gateway_eui: NotRequired[str]
    rf_region: NotRequired[str]
    join_eui_filters: NotRequired[list[list[str]]]
    net_id_filters: NotRequired[list[str]]
    sub_bands: NotRequired[list[int]]
    beaconing: NotRequired[BeaconingDict]
    max_eirp: NotRequired[float]
