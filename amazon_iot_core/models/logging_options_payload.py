from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_logging_options_payload import LogLevelLoggingOptionsPayloadOrStr


class LoggingOptionsPayload(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants access."""

    log_level: Optional[LogLevelLoggingOptionsPayloadOrStr] = Field(default=UNSET, alias="logLevel")
    """The log level."""


class LoggingOptionsPayloadDict(TypedDict):
    role_arn: str
    log_level: NotRequired[LogLevelLoggingOptionsPayloadOrStr]
