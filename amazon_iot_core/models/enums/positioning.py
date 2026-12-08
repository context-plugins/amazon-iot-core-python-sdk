from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Positioning(str, Enum):
    """The integration status of the Device Location feature for Sidewalk devices."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


PositioningOrStr: TypeAlias = Annotated[Positioning | str, open_enum_validator(Positioning)]
