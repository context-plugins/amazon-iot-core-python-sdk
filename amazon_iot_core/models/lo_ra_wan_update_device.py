from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_abp_v10_x import UpdateAbpV10X, UpdateAbpV10XDict
from .update_abp_v11 import UpdateAbpV11, UpdateAbpV11Dict
from .update_f_ports import UpdateFPorts, UpdateFPortsDict


class LoRaWanUpdateDevice(SdkBaseModel):
    device_profile_id: Optional[str] = Field(default=UNSET, alias="DeviceProfileId")
    """The ID of the device profile for the wireless device."""

    service_profile_id: Optional[str] = Field(default=UNSET, alias="ServiceProfileId")
    """The ID of the service profile."""

    abp_v1_1: Optional[UpdateAbpV11] = Field(default=UNSET, alias="AbpV1_1")
    abp_v1_0_x: Optional[UpdateAbpV10X] = Field(default=UNSET, alias="AbpV1_0_x")
    f_ports: Optional[UpdateFPorts] = Field(default=UNSET, alias="FPorts")


class LoRaWanUpdateDeviceDict(TypedDict):
    device_profile_id: NotRequired[str]
    service_profile_id: NotRequired[str]
    abp_v1_1: NotRequired[UpdateAbpV11Dict]
    abp_v1_0_x: NotRequired[UpdateAbpV10XDict]
    f_ports: NotRequired[UpdateFPortsDict]
