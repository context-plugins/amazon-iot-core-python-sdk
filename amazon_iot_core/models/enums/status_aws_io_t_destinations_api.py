from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTDestinationsApi(str, Enum):
    """The status of the topic rule destination. Valid values are: IN_PROGRESS A topic rule destination was created but
    has not been confirmed. You can set status to IN_PROGRESS by calling UpdateTopicRuleDestination. Calling
    UpdateTopicRuleDestination causes a new confirmation challenge to be sent to your confirmation endpoint. ENABLED
    Confirmation was completed, and traffic to this destination is allowed. You can set status to DISABLED by calling
    UpdateTopicRuleDestination. DISABLED Confirmation was completed, and traffic to this destination is not allowed. You
    can set status to ENABLED by calling U"""

    ENABLED = "ENABLED"
    IN_PROGRESS = "IN_PROGRESS"
    DISABLED = "DISABLED"
    ERROR = "ERROR"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAwsIoTDestinationsApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTDestinationsApi | str, open_enum_validator(StatusAwsIoTDestinationsApi)
]
