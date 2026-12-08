from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_wireless_gateway_task_entry import UpdateWirelessGatewayTaskEntry, UpdateWirelessGatewayTaskEntryDict


class ListWirelessGatewayTaskDefinitionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next set of results, or null if there are no additional results."""

    task_definitions: Optional[list[UpdateWirelessGatewayTaskEntry]] = Field(default=UNSET, alias="TaskDefinitions")
    """The list of task definitions."""


class ListWirelessGatewayTaskDefinitionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    task_definitions: NotRequired[list[UpdateWirelessGatewayTaskEntryDict]]
