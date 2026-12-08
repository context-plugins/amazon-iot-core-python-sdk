from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trace_content import TraceContent, TraceContentDict


class NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfiguration(SdkBaseModel):
    trace_content: Optional[TraceContent] = Field(default=UNSET, alias="TraceContent")
    wireless_devices_to_add: Optional[list[str]] = Field(default=UNSET, alias="WirelessDevicesToAdd")
    """Wireless device resources to add to the network analyzer configuration. Provide the WirelessDeviceId of the
    resource to add in the input array."""

    wireless_devices_to_remove: Optional[list[str]] = Field(default=UNSET, alias="WirelessDevicesToRemove")
    """Wireless device resources to remove from the network analyzer configuration. Provide the WirelessDeviceId of the
    resources to remove in the input array."""

    wireless_gateways_to_add: Optional[list[str]] = Field(default=UNSET, alias="WirelessGatewaysToAdd")
    """Wireless gateway resources to add to the network analyzer configuration. Provide the WirelessGatewayId of the
    resource to add in the input array."""

    wireless_gateways_to_remove: Optional[list[str]] = Field(default=UNSET, alias="WirelessGatewaysToRemove")
    """Wireless gateway resources to remove from the network analyzer configuration. Provide the WirelessGatewayId of
    the resources to remove in the input array."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    multicast_groups_to_add: Optional[list[str]] = Field(default=UNSET, alias="MulticastGroupsToAdd")
    """Multicast group resources to add to the network analyzer configuration. Provide the MulticastGroupId of the
    resource to add in the input array."""

    multicast_groups_to_remove: Optional[list[str]] = Field(default=UNSET, alias="MulticastGroupsToRemove")
    """Multicast group resources to remove from the network analyzer configuration. Provide the MulticastGroupId of the
    resources to remove in the input array."""


class NetworkAnalyzerConfigurationsRequestUpdateNetworkAnalyzerConfigurationDict(TypedDict):
    trace_content: NotRequired[TraceContentDict]
    wireless_devices_to_add: NotRequired[list[str]]
    wireless_devices_to_remove: NotRequired[list[str]]
    wireless_gateways_to_add: NotRequired[list[str]]
    wireless_gateways_to_remove: NotRequired[list[str]]
    description: NotRequired[str]
    multicast_groups_to_add: NotRequired[list[str]]
    multicast_groups_to_remove: NotRequired[list[str]]
