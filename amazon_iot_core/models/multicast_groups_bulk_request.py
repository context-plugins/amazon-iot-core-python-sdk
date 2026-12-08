from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .api_iotwireless_tag import ApiIotwirelessTag, ApiIotwirelessTagDict


class MulticastGroupsBulkRequest(SdkBaseModel):
    query_string: Optional[str] = Field(default=UNSET, alias="QueryString")
    tags: Optional[list[ApiIotwirelessTag]] = Field(default=UNSET, alias="Tags")


class MulticastGroupsBulkRequestDict(TypedDict):
    query_string: NotRequired[str]
    tags: NotRequired[list[ApiIotwirelessTagDict]]
