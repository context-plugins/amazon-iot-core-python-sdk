from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.log_level_aws_io_t_operations_api import LogLevelAwsIoTOperationsApiOrStr


class LogEventConfiguration(SdkBaseModel):
    event_type: str = Field(alias="eventType")
    """The type of event to log. These include event types like Connect, Publish, and Disconnect."""

    log_level: Optional[LogLevelAwsIoTOperationsApiOrStr] = Field(default=UNSET, alias="logLevel")
    """The logging level for the specified event type. Determines the verbosity of log messages generated for this event
    type."""

    log_destination: Optional[str] = Field(default=UNSET, alias="logDestination")
    """CloudWatch Log Group for event-based logging. Specifies where log events should be sent. The log destination for
    event-based logging overrides default Log Group for the specified event type and applies to all resources associated
    with that event."""


class LogEventConfigurationDict(TypedDict):
    event_type: str
    log_level: NotRequired[LogLevelAwsIoTOperationsApiOrStr]
    log_destination: NotRequired[str]
