from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusOpen(str, Enum):
    """The status of a tunnel. Valid values are: Open and Closed."""

    OPEN = "OPEN"
    CLOSED = "CLOSED"

    __str__ = str.__str__


StatusOpenOrStr: TypeAlias = Annotated[StatusOpen | str, open_enum_validator(StatusOpen)]
