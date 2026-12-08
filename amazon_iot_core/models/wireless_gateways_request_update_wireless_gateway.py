from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class WirelessGatewaysRequestUpdateWirelessGateway(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The new name of the resource. The following special characters aren't accepted: &lt;&gt;^#~$"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A new description of the resource."""

    join_eui_filters: Optional[list[list[str]]] = Field(default=UNSET, alias="JoinEuiFilters")
    net_id_filters: Optional[list[str]] = Field(default=UNSET, alias="NetIdFilters")
    max_eirp: Optional[float] = Field(default=UNSET, alias="MaxEirp")
    """The MaxEIRP value."""


class WirelessGatewaysRequestUpdateWirelessGatewayDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    join_eui_filters: NotRequired[list[list[str]]]
    net_id_filters: NotRequired[list[str]]
    max_eirp: NotRequired[float]
