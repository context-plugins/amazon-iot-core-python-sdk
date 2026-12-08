from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_io_t_tasks_api import StatusAwsIoTTasksApiOrStr


class GetWirelessGatewayTaskResponse(SdkBaseModel):
    wireless_gateway_id: Optional[str] = Field(default=UNSET, alias="WirelessGatewayId")
    """The ID of the wireless gateway."""

    wireless_gateway_task_definition_id: Optional[str] = Field(default=UNSET, alias="WirelessGatewayTaskDefinitionId")
    """The ID of the WirelessGatewayTask."""

    last_uplink_received_at: Optional[str] = Field(default=UNSET, alias="LastUplinkReceivedAt")
    """The date and time when the most recent uplink was received. This value is only valid for 3 months."""

    task_created_at: Optional[str] = Field(default=UNSET, alias="TaskCreatedAt")
    """The date and time when the task was created."""

    status: Optional[StatusAwsIoTTasksApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the request."""


class GetWirelessGatewayTaskResponseDict(TypedDict):
    wireless_gateway_id: NotRequired[str]
    wireless_gateway_task_definition_id: NotRequired[str]
    last_uplink_received_at: NotRequired[str]
    task_created_at: NotRequired[str]
    status: NotRequired[StatusAwsIoTTasksApiOrStr]
