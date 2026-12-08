from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TlsContext(SdkBaseModel):
    server_name: Optional[str] = Field(default=UNSET, alias="serverName")
    """The value of the serverName key in a TLS authorization request."""


class TlsContextDict(TypedDict):
    server_name: NotRequired[str]
