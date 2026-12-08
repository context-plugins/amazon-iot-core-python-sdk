from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingIndexingMode(str, Enum):
    """Thing indexing mode. Valid values are: REGISTRY – Your thing index contains registry data only.
    REGISTRY_AND_SHADOW - Your thing index contains registry and shadow data. OFF - Thing indexing is disabled."""

    OFF = "OFF"
    REGISTRY = "REGISTRY"
    REGISTRY_AND_SHADOW = "REGISTRY_AND_SHADOW"

    __str__ = str.__str__


ThingIndexingModeOrStr: TypeAlias = Annotated[ThingIndexingMode | str, open_enum_validator(ThingIndexingMode)]
