from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFuotaTaskResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    id: Optional[str] = Field(default=UNSET, alias="Id")


class CreateFuotaTaskResponseDict(TypedDict):
    arn: NotRequired[str]
    id: NotRequired[str]
