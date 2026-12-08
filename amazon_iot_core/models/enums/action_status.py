from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionStatus(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"
    SKIPPED = "SKIPPED"
    PENDING = "PENDING"

    __str__ = str.__str__


ActionStatusOrStr: TypeAlias = Annotated[ActionStatus | str, open_enum_validator(ActionStatus)]
