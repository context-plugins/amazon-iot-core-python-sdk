from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MulticastGroup(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    name: Optional[str] = Field(default=UNSET, alias="Name")


class MulticastGroupDict(TypedDict):
    id: NotRequired[str]
    arn: NotRequired[str]
    name: NotRequired[str]
