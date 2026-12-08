from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTThingRegistrationTasksApi(str, Enum):
    """The status of the bulk thing provisioning task."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    CANCELLING = "Cancelling"

    __str__ = str.__str__


StatusAwsIoTThingRegistrationTasksApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTThingRegistrationTasksApi | str, open_enum_validator(StatusAwsIoTThingRegistrationTasksApi)
]
