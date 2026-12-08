from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsJobPresignedUrlConfig(SdkBaseModel):
    expires_in_sec: Optional[int] = Field(default=UNSET, alias="expiresInSec")
    """How long (in seconds) pre-signed URLs are valid. Valid values are 60 - 3600, the default value is 1800 seconds.
    Pre-signed URLs are generated when a request for the job document is received."""


class AwsJobPresignedUrlConfigDict(TypedDict):
    expires_in_sec: NotRequired[int]
