from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Destination(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """The S3 bucket that contains the updated firmware."""

    prefix: Optional[str] = UNSET
    """The S3 prefix."""


class S3DestinationDict(TypedDict):
    bucket: NotRequired[str]
    prefix: NotRequired[str]
