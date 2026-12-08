from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListThingRegistrationTasks(str, Enum):
    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    CANCELLED = "Cancelled"
    CANCELLING = "Cancelling"

    __str__ = str.__str__


StatusListThingRegistrationTasksOrStr: TypeAlias = Annotated[
    StatusListThingRegistrationTasks | str, open_enum_validator(StatusListThingRegistrationTasks)
]
