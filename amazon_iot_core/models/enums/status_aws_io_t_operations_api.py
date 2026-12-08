from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTOperationsApi(str, Enum):
    """The connection status of the tunnel. Valid values are CONNECTED and DISCONNECTED."""

    CONNECTED = "CONNECTED"
    DISCONNECTED = "DISCONNECTED"

    __str__ = str.__str__


StatusAwsIoTOperationsApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTOperationsApi | str, open_enum_validator(StatusAwsIoTOperationsApi)
]
