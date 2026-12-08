from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateWirelessGatewayTaskDefinitionResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the new wireless gateway task definition."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""


class CreateWirelessGatewayTaskDefinitionResponseDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
