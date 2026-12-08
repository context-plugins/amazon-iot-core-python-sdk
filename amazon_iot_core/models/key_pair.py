from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class KeyPair(SdkBaseModel):
    public_key: Optional[str] = Field(default=UNSET, alias="PublicKey")
    """The public key."""

    private_key: Optional[str] = Field(default=UNSET, alias="PrivateKey")
    """The private key."""


class KeyPairDict(TypedDict):
    public_key: NotRequired[str]
    private_key: NotRequired[str]
