from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PresignedUrlConfig(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of an IAM role that grants permission to download files from the S3 bucket where the job data/updates are
    stored. The role must also grant permission for IoT to download the files. For information about addressing the
    confused deputy problem, see cross-service confused deputy prevention in the Amazon Web Services IoT Core developer
    guide."""

    expires_in_sec: Optional[int] = Field(default=UNSET, alias="expiresInSec")
    """How long (in seconds) pre-signed URLs are valid. Valid values are 60 - 3600, the default value is 3600 seconds.
    Pre-signed URLs are generated when Jobs receives an MQTT request for the job document."""


class PresignedUrlConfigDict(TypedDict):
    role_arn: NotRequired[str]
    expires_in_sec: NotRequired[int]
