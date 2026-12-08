from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingGroupIndexingMode(str, Enum):
    """Thing group indexing mode."""

    OFF = "OFF"
    ON = "ON"

    __str__ = str.__str__


ThingGroupIndexingModeOrStr: TypeAlias = Annotated[
    ThingGroupIndexingMode | str, open_enum_validator(ThingGroupIndexingMode)
]
