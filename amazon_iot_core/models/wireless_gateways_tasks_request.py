from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WirelessGatewaysTasksRequest(SdkBaseModel):
    wireless_gateway_task_definition_id: str = Field(alias="WirelessGatewayTaskDefinitionId")
    """The ID of the WirelessGatewayTaskDefinition."""


class WirelessGatewaysTasksRequestDict(TypedDict):
    wireless_gateway_task_definition_id: str
