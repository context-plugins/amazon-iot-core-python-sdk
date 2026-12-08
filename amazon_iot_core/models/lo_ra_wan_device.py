from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .abp_v10_x import AbpV10X, AbpV10XDict
from .abp_v11 import AbpV11, AbpV11Dict
from .f_ports import FPorts, FPortsDict
from .otaa_v10_x import OtaaV10X, OtaaV10XDict
from .otaa_v11 import OtaaV11, OtaaV11Dict


class LoRaWanDevice(SdkBaseModel):
    dev_eui: Optional[str] = Field(default=UNSET, alias="DevEui")
    """The DevEUI value."""

    device_profile_id: Optional[str] = Field(default=UNSET, alias="DeviceProfileId")
    """The ID of the device profile for the new wireless device."""

    service_profile_id: Optional[str] = Field(default=UNSET, alias="ServiceProfileId")
    """The ID of the service profile."""

    otaa_v1_1: Optional[OtaaV11] = Field(default=UNSET, alias="OtaaV1_1")
    otaa_v1_0_x: Optional[OtaaV10X] = Field(default=UNSET, alias="OtaaV1_0_x")
    abp_v1_1: Optional[AbpV11] = Field(default=UNSET, alias="AbpV1_1")
    abp_v1_0_x: Optional[AbpV10X] = Field(default=UNSET, alias="AbpV1_0_x")
    f_ports: Optional[FPorts] = Field(default=UNSET, alias="FPorts")


class LoRaWanDeviceDict(TypedDict):
    dev_eui: NotRequired[str]
    device_profile_id: NotRequired[str]
    service_profile_id: NotRequired[str]
    otaa_v1_1: NotRequired[OtaaV11Dict]
    otaa_v1_0_x: NotRequired[OtaaV10XDict]
    abp_v1_1: NotRequired[AbpV11Dict]
    abp_v1_0_x: NotRequired[AbpV10XDict]
    f_ports: NotRequired[FPortsDict]
