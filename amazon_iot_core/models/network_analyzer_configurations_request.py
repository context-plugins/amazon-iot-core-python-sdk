from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_iotwireless_tag import ApiIotwirelessTag, ApiIotwirelessTagDict
from .trace_content import TraceContent, TraceContentDict


class NetworkAnalyzerConfigurationsRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    trace_content: Optional[TraceContent] = Field(default=UNSET, alias="TraceContent")
    wireless_devices: Optional[list[str]] = Field(default=UNSET, alias="WirelessDevices")
    """Wireless device resources to add to the network analyzer configuration. Provide the WirelessDeviceId of the
    resource to add in the input array."""

    wireless_gateways: Optional[list[str]] = Field(default=UNSET, alias="WirelessGateways")
    """Wireless gateway resources to add to the network analyzer configuration. Provide the WirelessGatewayId of the
    resource to add in the input array."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    tags: Optional[list[ApiIotwirelessTag]] = Field(default=UNSET, alias="Tags")
    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    multicast_groups: Optional[list[str]] = Field(default=UNSET, alias="MulticastGroups")
    """Multicast Group resources to add to the network analyzer configruation. Provide the MulticastGroupId of the
    resource to add in the input array."""


class NetworkAnalyzerConfigurationsRequestDict(TypedDict):
    name: str
    trace_content: NotRequired[TraceContentDict]
    wireless_devices: NotRequired[list[str]]
    wireless_gateways: NotRequired[list[str]]
    description: NotRequired[str]
    tags: NotRequired[list[ApiIotwirelessTagDict]]
    client_request_token: NotRequired[str]
    multicast_groups: NotRequired[list[str]]
