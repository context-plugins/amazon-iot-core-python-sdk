from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_iotwireless_tag import ApiIotwirelessTag, ApiIotwirelessTagDict
from .enums.positioning_enabled import PositioningEnabledOrStr
from .enums.type_sidewalk import TypeSidewalkOrStr
from .lo_ra_wan_device import LoRaWanDevice, LoRaWanDeviceDict
from .sidewalk_create_wireless_device import SidewalkCreateWirelessDevice, SidewalkCreateWirelessDeviceDict


class WirelessDevicesRequest(SdkBaseModel):
    type_: TypeSidewalkOrStr = Field(alias="Type")
    """The wireless device type."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the new resource. The following special characters aren't accepted: &lt;&gt;^#~$"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the new resource."""

    destination_name: str = Field(alias="DestinationName")
    """The name of the destination to assign to the new wireless device."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """Each resource must have a unique client request token. The client token is used to implement idempotency. It
    ensures that the request completes no more than one time. If you retry a request with the same token and the same
    parameters, the request will complete successfully. However, if you try to create a new resource using the same
    token but different parameters, an HTTP 409 conflict occurs. If you omit this value, AWS SDKs will automatically
    generate a unique client request. For more information about idempotency, see Ensuring idempotency in Amazon EC2 API
    requests."""

    lo_ra_wan: Optional[LoRaWanDevice] = Field(default=UNSET, alias="LoRaWAN")
    tags: Optional[list[ApiIotwirelessTag]] = Field(default=UNSET, alias="Tags")
    """The tags to attach to the new wireless device. Tags are metadata that you can use to manage a resource."""

    positioning: Optional[PositioningEnabledOrStr] = Field(default=UNSET, alias="Positioning")
    """The integration status of the Device Location feature for LoRaWAN and Sidewalk devices."""

    sidewalk: Optional[SidewalkCreateWirelessDevice] = Field(default=UNSET, alias="Sidewalk")


class WirelessDevicesRequestDict(TypedDict):
    type_: TypeSidewalkOrStr
    name: NotRequired[str]
    description: NotRequired[str]
    destination_name: str
    client_request_token: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanDeviceDict]
    tags: NotRequired[list[ApiIotwirelessTagDict]]
    positioning: NotRequired[PositioningEnabledOrStr]
    sidewalk: NotRequired[SidewalkCreateWirelessDeviceDict]
