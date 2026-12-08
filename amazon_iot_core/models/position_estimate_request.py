from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .advanced_configuration import AdvancedConfiguration, AdvancedConfigurationDict
from .cell_towers import CellTowers, CellTowersDict
from .gnss import Gnss, GnssDict
from .gnss_multi_frame import GnssMultiFrame, GnssMultiFrameDict
from .ip import Ip, IpDict
from .wi_fi_access_point import WiFiAccessPoint, WiFiAccessPointDict


class PositionEstimateRequest(SdkBaseModel):
    wi_fi_access_points: Optional[list[WiFiAccessPoint]] = Field(default=UNSET, alias="WiFiAccessPoints")
    """Retrieves an estimated device position by resolving WLAN measurement data. The position is resolved using HERE's
    Wi-Fi based solver."""

    cell_towers: Optional[CellTowers] = Field(default=UNSET, alias="CellTowers")
    ip: Optional[Ip] = Field(default=UNSET, alias="Ip")
    gnss: Optional[Gnss] = Field(default=UNSET, alias="Gnss")
    gnss_multi_frame: Optional[GnssMultiFrame] = Field(default=UNSET, alias="GnssMultiFrame")
    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """Optional information that specifies the time when the position information will be resolved. It uses the Unix
    timestamp format. If not specified, the time at which the request was received will be used."""

    advanced_configuration: Optional[AdvancedConfiguration] = Field(default=UNSET, alias="AdvancedConfiguration")


class PositionEstimateRequestDict(TypedDict):
    wi_fi_access_points: NotRequired[list[WiFiAccessPointDict]]
    cell_towers: NotRequired[CellTowersDict]
    ip: NotRequired[IpDict]
    gnss: NotRequired[GnssDict]
    gnss_multi_frame: NotRequired[GnssMultiFrameDict]
    timestamp: NotRequired[RFC3339DateTime]
    advanced_configuration: NotRequired[AdvancedConfigurationDict]
