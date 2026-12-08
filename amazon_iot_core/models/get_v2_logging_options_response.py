from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.default_log_level_aws_io_t_operations_api import DefaultLogLevelAwsIoTOperationsApiOrStr
from .log_event_configuration import LogEventConfiguration, LogEventConfigurationDict


class GetV2LoggingOptionsResponse(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role ARN IoT uses to write to your CloudWatch logs."""

    default_log_level: Optional[DefaultLogLevelAwsIoTOperationsApiOrStr] = Field(default=UNSET, alias="defaultLogLevel")
    """The default log level."""

    disable_all_logs: Optional[bool] = Field(default=UNSET, alias="disableAllLogs")
    """Disables all logs."""

    event_configurations: Optional[list[LogEventConfiguration]] = Field(default=UNSET, alias="eventConfigurations")
    """The list of event configurations that override account-level logging."""


class GetV2LoggingOptionsResponseDict(TypedDict):
    role_arn: NotRequired[str]
    default_log_level: NotRequired[DefaultLogLevelAwsIoTOperationsApiOrStr]
    disable_all_logs: NotRequired[bool]
    event_configurations: NotRequired[list[LogEventConfigurationDict]]
