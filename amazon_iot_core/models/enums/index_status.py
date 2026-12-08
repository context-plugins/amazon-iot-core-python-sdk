from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IndexStatus(str, Enum):
    """The index status."""

    ACTIVE = "ACTIVE"
    BUILDING = "BUILDING"
    REBUILDING = "REBUILDING"

    __str__ = str.__str__


IndexStatusOrStr: TypeAlias = Annotated[IndexStatus | str, open_enum_validator(IndexStatus)]
