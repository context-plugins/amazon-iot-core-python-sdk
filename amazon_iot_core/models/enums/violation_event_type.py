from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ViolationEventType(str, Enum):
    """The type of violation event."""

    IN_ALARM = "in-alarm"
    ALARM_CLEARED = "alarm-cleared"
    ALARM_INVALIDATED = "alarm-invalidated"

    __str__ = str.__str__


ViolationEventTypeOrStr: TypeAlias = Annotated[ViolationEventType | str, open_enum_validator(ViolationEventType)]
