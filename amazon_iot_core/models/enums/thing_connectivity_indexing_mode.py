from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingConnectivityIndexingMode(str, Enum):
    """Thing connectivity indexing mode. Valid values are: STATUS – Your thing index contains connectivity status. To
    enable thing connectivity indexing, thingIndexMode must not be set to OFF. OFF - Thing connectivity status indexing
    is disabled."""

    OFF = "OFF"
    STATUS = "STATUS"

    __str__ = str.__str__


ThingConnectivityIndexingModeOrStr: TypeAlias = Annotated[
    ThingConnectivityIndexingMode | str, open_enum_validator(ThingConnectivityIndexingMode)
]
