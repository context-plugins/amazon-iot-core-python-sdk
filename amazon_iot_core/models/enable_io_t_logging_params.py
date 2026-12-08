from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.log_level import LogLevelOrStr


class EnableIoTLoggingParams(SdkBaseModel):
    role_arn_for_logging: str = Field(alias="roleArnForLogging")
    """The Amazon Resource Name (ARN) of the IAM role used for logging."""

    log_level: LogLevelOrStr = Field(alias="logLevel")
    """Specifies the type of information to be logged."""


class EnableIoTLoggingParamsDict(TypedDict):
    role_arn_for_logging: str
    log_level: LogLevelOrStr
