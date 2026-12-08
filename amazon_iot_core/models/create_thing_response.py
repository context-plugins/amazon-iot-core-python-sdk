from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateThingResponse(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the new thing."""

    thing_arn: Optional[str] = Field(default=UNSET, alias="thingArn")
    """The ARN of the new thing."""

    thing_id: Optional[str] = Field(default=UNSET, alias="thingId")
    """The thing ID."""


class CreateThingResponseDict(TypedDict):
    thing_name: NotRequired[str]
    thing_arn: NotRequired[str]
    thing_id: NotRequired[str]
