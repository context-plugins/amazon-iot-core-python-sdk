from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PositioningEnabled(str, Enum):
    """The integration status of the Device Location feature for LoRaWAN and Sidewalk devices."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


PositioningEnabledOrStr: TypeAlias = Annotated[PositioningEnabled | str, open_enum_validator(PositioningEnabled)]
