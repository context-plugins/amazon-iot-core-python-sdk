from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventAwsIoTOperationsApi(str, Enum):
    """Sidewalk device status notification."""

    DISCOVERED = "discovered"
    LOST = "lost"
    ACK = "ack"
    NACK = "nack"
    PASSTHROUGH = "passthrough"

    __str__ = str.__str__


EventAwsIoTOperationsApiOrStr: TypeAlias = Annotated[
    EventAwsIoTOperationsApi | str, open_enum_validator(EventAwsIoTOperationsApi)
]
