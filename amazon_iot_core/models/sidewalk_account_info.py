from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SidewalkAccountInfo(SdkBaseModel):
    amazon_id: Optional[str] = Field(default=UNSET, alias="AmazonId")
    """The Sidewalk Amazon ID."""

    app_server_private_key: Optional[str] = Field(default=UNSET, alias="AppServerPrivateKey")
    """The Sidewalk application server private key."""


class SidewalkAccountInfoDict(TypedDict):
    amazon_id: NotRequired[str]
    app_server_private_key: NotRequired[str]
