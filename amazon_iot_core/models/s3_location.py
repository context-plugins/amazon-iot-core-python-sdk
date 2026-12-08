from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Location(SdkBaseModel):
    bucket: Optional[str] = UNSET
    """The S3 bucket."""

    key: Optional[str] = UNSET
    """The S3 key."""

    version: Optional[str] = UNSET
    """The S3 bucket version."""


class S3LocationDict(TypedDict):
    bucket: NotRequired[str]
    key: NotRequired[str]
    version: NotRequired[str]
