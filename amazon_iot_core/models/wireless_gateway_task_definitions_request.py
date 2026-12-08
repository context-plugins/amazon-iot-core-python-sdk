from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_iotwireless_tag import ApiIotwirelessTag, ApiIotwirelessTagDict
from .update_wireless_gateway_task_create import UpdateWirelessGatewayTaskCreate, UpdateWirelessGatewayTaskCreateDict


class WirelessGatewayTaskDefinitionsRequest(SdkBaseModel):
    auto_create_tasks: bool = Field(alias="AutoCreateTasks")
    """Whether to automatically create tasks using this task definition for all gateways with the specified current
    version. If false, the task must me created by calling CreateWirelessGatewayTask."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the new resource."""

    update: Optional[UpdateWirelessGatewayTaskCreate] = Field(default=UNSET, alias="Update")
    client_request_token: Optional[str] = Field(default=UNSET, alias="ClientRequestToken")
    """Each resource must have a unique client request token. The client token is used to implement idempotency. It
    ensures that the request completes no more than one time. If you retry a request with the same token and the same
    parameters, the request will complete successfully. However, if you try to create a new resource using the same
    token but different parameters, an HTTP 409 conflict occurs. If you omit this value, AWS SDKs will automatically
    generate a unique client request. For more information about idempotency, see Ensuring idempotency in Amazon EC2 API
    requests."""

    tags: Optional[list[ApiIotwirelessTag]] = Field(default=UNSET, alias="Tags")
    """The tags to attach to the specified resource. Tags are metadata that you can use to manage a resource."""


class WirelessGatewayTaskDefinitionsRequestDict(TypedDict):
    auto_create_tasks: bool
    name: NotRequired[str]
    update: NotRequired[UpdateWirelessGatewayTaskCreateDict]
    client_request_token: NotRequired[str]
    tags: NotRequired[list[ApiIotwirelessTagDict]]
