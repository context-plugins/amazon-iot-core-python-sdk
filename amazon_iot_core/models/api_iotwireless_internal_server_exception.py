from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiIotwirelessInternalServerException(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")


class ApiIotwirelessInternalServerExceptionDict(TypedDict):
    message: NotRequired[str]
