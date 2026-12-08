from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NamedShadowIndexingMode(str, Enum):
    """Named shadow indexing mode. Valid values are: ON – Your thing index contains named shadow. To enable thing named
    shadow indexing, namedShadowIndexingMode must not be set to OFF. OFF - Named shadow indexing is disabled. For more
    information about Shadows, see IoT Device Shadow service."""

    OFF = "OFF"
    ON = "ON"

    __str__ = str.__str__


NamedShadowIndexingModeOrStr: TypeAlias = Annotated[
    NamedShadowIndexingMode | str, open_enum_validator(NamedShadowIndexingMode)
]
