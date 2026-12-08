from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_aws_io_t_logging_options_api import LogLevelAwsIoTLoggingOptionsApiOrStr


class GetLoggingOptionsResponse(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the IAM role that grants access."""

    log_level: Optional[LogLevelAwsIoTLoggingOptionsApiOrStr] = Field(default=UNSET, alias="logLevel")
    """The logging level."""


class GetLoggingOptionsResponseDict(TypedDict):
    role_arn: NotRequired[str]
    log_level: NotRequired[LogLevelAwsIoTLoggingOptionsApiOrStr]
