from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SidewalkAccountInfoWithFingerprint(SdkBaseModel):
    amazon_id: Optional[str] = Field(default=UNSET, alias="AmazonId")
    """The Sidewalk Amazon ID."""

    fingerprint: Optional[str] = Field(default=UNSET, alias="Fingerprint")
    """The fingerprint of the Sidewalk application server private key."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name of the resource."""


class SidewalkAccountInfoWithFingerprintDict(TypedDict):
    amazon_id: NotRequired[str]
    fingerprint: NotRequired[str]
    arn: NotRequired[str]
