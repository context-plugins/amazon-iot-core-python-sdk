from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_iotwireless_tag import ApiIotwirelessTag, ApiIotwirelessTagDict
from .lo_ra_wan_device_profile import LoRaWanDeviceProfile, LoRaWanDeviceProfileDict


class DeviceProfilesRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the new resource. The following special characters aren't accepted: &lt;&gt;^#~$"""

    lo_ra_wan: Optional[LoRaWanDeviceProfile] = Field(default=UNSET, alias="LoRaWAN")
    tags: Optional[list[ApiIotwirelessTag]] = Field(default=UNSET, alias="Tags")
    """The tags to attach to the new device profile. Tags are metadata that you can use to manage a resource."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """Each resource must have a unique client request token. The client token is used to implement idempotency. It
    ensures that the request completes no more than one time. If you retry a request with the same token and the same
    parameters, the request will complete successfully. However, if you try to create a new resource using the same
    token but different parameters, an HTTP 409 conflict occurs. If you omit this value, AWS SDKs will automatically
    generate a unique client request. For more information about idempotency, see Ensuring idempotency in Amazon EC2 API
    requests."""

    sidewalk: Optional[dict[str, Any]] = Field(default=UNSET, alias="Sidewalk")


class DeviceProfilesRequestDict(TypedDict):
    name: NotRequired[str]
    lo_ra_wan: NotRequired[LoRaWanDeviceProfileDict]
    tags: NotRequired[list[ApiIotwirelessTagDict]]
    client_request_token: NotRequired[str]
    sidewalk: NotRequired[dict[str, Any]]
