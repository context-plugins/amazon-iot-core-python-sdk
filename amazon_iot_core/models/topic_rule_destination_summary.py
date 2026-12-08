from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_io_t_destinations_api import StatusAwsIoTDestinationsApiOrStr
from .http_url_destination_summary import HttpUrlDestinationSummary, HttpUrlDestinationSummaryDict
from .influx_db_destination_summary import InfluxDbDestinationSummary, InfluxDbDestinationSummaryDict
from .vpc_destination_summary import VpcDestinationSummary, VpcDestinationSummaryDict


class TopicRuleDestinationSummary(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The topic rule destination ARN."""

    status: Optional[StatusAwsIoTDestinationsApiOrStr] = UNSET
    """The status of the topic rule destination. Valid values are: IN_PROGRESS A topic rule destination was created but
    has not been confirmed. You can set status to IN_PROGRESS by calling UpdateTopicRuleDestination. Calling
    UpdateTopicRuleDestination causes a new confirmation challenge to be sent to your confirmation endpoint. ENABLED
    Confirmation was completed, and traffic to this destination is allowed. You can set status to DISABLED by calling
    UpdateTopicRuleDestination. DISABLED Confirmation was completed, and traffic to this destination is not allowed. You
    can set status to ENABLED by calling U"""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time when the topic rule destination was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The date and time when the topic rule destination was last updated."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason the topic rule destination is in the current status."""

    http_url_summary: Optional[HttpUrlDestinationSummary] = Field(default=UNSET, alias="httpUrlSummary")
    vpc_destination_summary: Optional[VpcDestinationSummary] = Field(default=UNSET, alias="vpcDestinationSummary")
    influx_db_summary: Optional[InfluxDbDestinationSummary] = Field(default=UNSET, alias="influxDBSummary")


class TopicRuleDestinationSummaryDict(TypedDict):
    arn: NotRequired[str]
    status: NotRequired[StatusAwsIoTDestinationsApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    status_reason: NotRequired[str]
    http_url_summary: NotRequired[HttpUrlDestinationSummaryDict]
    vpc_destination_summary: NotRequired[VpcDestinationSummaryDict]
    influx_db_summary: NotRequired[InfluxDbDestinationSummaryDict]
