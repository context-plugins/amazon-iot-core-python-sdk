from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_aws_io_t_destinations_api import StatusAwsIoTDestinationsApiOrStr


class DestinationsRequestUpdateTopicRuleDestination(SdkBaseModel):
    arn: str
    """The ARN of the topic rule destination."""

    status: StatusAwsIoTDestinationsApiOrStr
    """The status of the topic rule destination. Valid values are: IN_PROGRESS A topic rule destination was created but
    has not been confirmed. You can set status to IN_PROGRESS by calling UpdateTopicRuleDestination. Calling
    UpdateTopicRuleDestination causes a new confirmation challenge to be sent to your confirmation endpoint. ENABLED
    Confirmation was completed, and traffic to this destination is allowed. You can set status to DISABLED by calling
    UpdateTopicRuleDestination. DISABLED Confirmation was completed, and traffic to this destination is not allowed. You
    can set status to ENABLED by calling U"""


class DestinationsRequestUpdateTopicRuleDestinationDict(TypedDict):
    arn: str
    status: StatusAwsIoTDestinationsApiOrStr
