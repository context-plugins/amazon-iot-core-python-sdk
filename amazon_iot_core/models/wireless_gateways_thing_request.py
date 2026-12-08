from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class WirelessGatewaysThingRequest(SdkBaseModel):
    thing_arn: str = Field(alias="ThingArn")
    """The ARN of the thing to associate with the wireless gateway."""


class WirelessGatewaysThingRequestDict(TypedDict):
    thing_arn: str
