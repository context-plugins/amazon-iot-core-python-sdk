from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateServiceProfileResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the new resource."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the new service profile."""


class CreateServiceProfileResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
