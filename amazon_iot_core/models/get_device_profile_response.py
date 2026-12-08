from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_device_profile import LoRaWanDeviceProfile, LoRaWanDeviceProfileDict
from .sidewalk_get_device_profile import SidewalkGetDeviceProfile, SidewalkGetDeviceProfileDict


class GetDeviceProfileResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the device profile."""

    lo_ra_wan: Optional[LoRaWanDeviceProfile] = Field(default=UNSET, alias="LoRaWAN")
    sidewalk: Optional[SidewalkGetDeviceProfile] = Field(default=UNSET, alias="Sidewalk")


class GetDeviceProfileResponseDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    id: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanDeviceProfileDict]
    sidewalk: NotRequired[SidewalkGetDeviceProfileDict]
