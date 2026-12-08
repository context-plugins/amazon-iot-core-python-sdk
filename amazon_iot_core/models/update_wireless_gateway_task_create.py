from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lo_ra_wan_update_gateway_task_create import LoRaWanUpdateGatewayTaskCreate, LoRaWanUpdateGatewayTaskCreateDict


class UpdateWirelessGatewayTaskCreate(SdkBaseModel):
    update_data_source: Optional[str] = Field(default=UNSET, alias="UpdateDataSource")
    """The link to the S3 bucket."""

    update_data_role: Optional[str] = Field(default=UNSET, alias="UpdateDataRole")
    """The IAM role used to read data from the S3 bucket."""

    lo_ra_wan: Optional[LoRaWanUpdateGatewayTaskCreate] = Field(default=UNSET, alias="LoRaWAN")


class UpdateWirelessGatewayTaskCreateDict(TypedDict):
    update_data_source: NotRequired[str]
    update_data_role: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanUpdateGatewayTaskCreateDict]
