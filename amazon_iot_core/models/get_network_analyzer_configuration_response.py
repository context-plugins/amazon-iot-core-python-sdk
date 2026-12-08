from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trace_content import TraceContent, TraceContentDict


class GetNetworkAnalyzerConfigurationResponse(SdkBaseModel):
    trace_content: Optional[TraceContent] = Field(default=UNSET, alias="TraceContent")
    wireless_devices: Optional[list[str]] = Field(default=UNSET, alias="WirelessDevices")
    """List of wireless device resources that have been added to the network analyzer configuration."""

    wireless_gateways: Optional[list[str]] = Field(default=UNSET, alias="WirelessGateways")
    """List of wireless gateway resources that have been added to the network analyzer configuration."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the new resource."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    multicast_groups: Optional[list[str]] = Field(default=UNSET, alias="MulticastGroups")
    """List of multicast group resources that have been added to the network analyzer configuration."""


class GetNetworkAnalyzerConfigurationResponseDict(TypedDict):
    trace_content: NotRequired[TraceContentDict]
    wireless_devices: NotRequired[list[str]]
    wireless_gateways: NotRequired[list[str]]
    description: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
    multicast_groups: NotRequired[list[str]]
