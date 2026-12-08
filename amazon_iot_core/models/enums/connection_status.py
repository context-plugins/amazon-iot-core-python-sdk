from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionStatus(str, Enum):
    """The connection status of the wireless gateway."""

    CONNECTED = "Connected"
    DISCONNECTED = "Disconnected"

    __str__ = str.__str__


ConnectionStatusOrStr: TypeAlias = Annotated[ConnectionStatus | str, open_enum_validator(ConnectionStatus)]
