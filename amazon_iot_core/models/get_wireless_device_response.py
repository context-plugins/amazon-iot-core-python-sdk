from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.positioning_enabled import PositioningEnabledOrStr
from .enums.type_sidewalk import TypeSidewalkOrStr
from .lo_ra_wan_device import LoRaWanDevice, LoRaWanDeviceDict
from .sidewalk_device import SidewalkDevice, SidewalkDeviceDict


class GetWirelessDeviceResponse(SdkBaseModel):
    type_: Optional[TypeSidewalkOrStr] = Field(default=UNSET, alias="Type")
    """The wireless device type."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the resource."""

    destination_name: Optional[str] = Field(default=UNSET, alias="DestinationName")
    """The name of the destination to which the device is assigned."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the wireless device."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""

    thing_name: Optional[str] = Field(default=UNSET, alias="ThingName")
    """The name of the thing associated with the wireless device. The value is empty if a thing isn't associated with
    the device."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="ThingArn")
    """The ARN of the thing associated with the wireless device."""

    lo_ra_wan: Optional[LoRaWanDevice] = Field(default=UNSET, alias="LoRaWAN")
    sidewalk: Optional[SidewalkDevice] = Field(default=UNSET, alias="Sidewalk")
    positioning: Optional[PositioningEnabledOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for LoRaWAN and Sidewalk devices."""


class GetWirelessDeviceResponseDict(TypedDict):
    type_: NotRequired[TypeSidewalkOrStr]
    name: NotRequired[str]
    description: NotRequired[str]
    destination_name: NotRequired[str]
    id: NotRequired[str]
    arn: NotRequired[str]
    thing_name: NotRequired[str]
    thing_arn: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanDeviceDict]
    sidewalk: NotRequired[SidewalkDeviceDict]
    positioning: NotRequired[PositioningEnabledOrStr]
