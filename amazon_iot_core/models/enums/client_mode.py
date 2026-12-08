from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClientMode(str, Enum):
    """The mode of the client that will use the client token, which can be either the source or destination, or both
    source and destination."""

    SOURCE = "SOURCE"
    DESTINATION = "DESTINATION"
    ALL = "ALL"

    __str__ = str.__str__


ClientModeOrStr: TypeAlias = Annotated[ClientMode | str, open_enum_validator(ClientMode)]
