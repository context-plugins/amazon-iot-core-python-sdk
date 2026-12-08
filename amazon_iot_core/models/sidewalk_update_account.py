from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SidewalkUpdateAccount(SdkBaseModel):
    app_server_private_key: Optional[str] = Field(default=UNSET, alias="AppServerPrivateKey")
    """The new Sidewalk application server private key."""


class SidewalkUpdateAccountDict(TypedDict):
    app_server_private_key: NotRequired[str]
