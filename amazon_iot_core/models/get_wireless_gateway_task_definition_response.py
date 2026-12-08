from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_wireless_gateway_task_create import UpdateWirelessGatewayTaskCreate, UpdateWirelessGatewayTaskCreateDict


class GetWirelessGatewayTaskDefinitionResponse(SdkBaseModel):
    auto_create_tasks: Optional[bool] = Field(default=UNSET, alias="AutoCreateTasks")
    """Whether to automatically create tasks using this task definition for all gateways with the specified current
    version. If false, the task must me created by calling CreateWirelessGatewayTask."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource."""

    update: Optional[UpdateWirelessGatewayTaskCreate] = Field(default=UNSET, alias="Update")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""


class GetWirelessGatewayTaskDefinitionResponseDict(TypedDict):
    auto_create_tasks: NotRequired[bool]
    name: NotRequired[str]
    update: NotRequired[UpdateWirelessGatewayTaskCreateDict]
    arn: NotRequired[str]
