from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_log_level_v2_logging_options_request import DefaultLogLevelV2LoggingOptionsRequestOrStr
from .log_event_configuration import LogEventConfiguration, LogEventConfigurationDict


class V2LoggingOptionsRequest(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the role that allows IoT to write to Cloudwatch logs."""

    default_log_level: Optional[DefaultLogLevelV2LoggingOptionsRequestOrStr] = Field(
        default=UNSET, alias="defaultLogLevel"
    )
    """The default logging level."""

    disable_all_logs: Optional[bool] = Field(default=UNSET, alias="disableAllLogs")
    """If true all logs are disabled. The default is false."""

    event_configurations: Optional[list[LogEventConfiguration]] = Field(default=UNSET, alias="eventConfigurations")
    """The list of event configurations that override account-level logging."""


class V2LoggingOptionsRequestDict(TypedDict):
    role_arn: NotRequired[str]
    default_log_level: NotRequired[DefaultLogLevelV2LoggingOptionsRequestOrStr]
    disable_all_logs: NotRequired[bool]
    event_configurations: NotRequired[list[LogEventConfigurationDict]]
