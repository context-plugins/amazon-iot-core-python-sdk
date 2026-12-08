from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_io_t_tasks_api import StatusAwsIoTTasksApiOrStr


class CreateWirelessGatewayTaskResponse(SdkBaseModel):
    wireless_gateway_task_definition_id: Optional[str] = Field(default=UNSET, alias="WirelessGatewayTaskDefinitionId")
    """The ID of the WirelessGatewayTaskDefinition."""

    status: Optional[StatusAwsIoTTasksApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the request."""


class CreateWirelessGatewayTaskResponseDict(TypedDict):
    wireless_gateway_task_definition_id: NotRequired[str]
    status: NotRequired[StatusAwsIoTTasksApiOrStr]
