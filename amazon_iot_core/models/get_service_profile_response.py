from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_get_service_profile_info import LoRaWanGetServiceProfileInfo, LoRaWanGetServiceProfileInfoDict


class GetServiceProfileResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the service profile."""

    lo_ra_wan: Optional[LoRaWanGetServiceProfileInfo] = Field(default=UNSET, alias="LoRaWAN")


class GetServiceProfileResponseDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    id: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanGetServiceProfileInfoDict]
