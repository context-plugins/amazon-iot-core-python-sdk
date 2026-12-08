from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PositioningWirelessDeviceStatistics(str, Enum):
    """The integration status of the Device Location feature for LoRaWAN and Amazon Sidewalk enabled devices."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


PositioningWirelessDeviceStatisticsOrStr: TypeAlias = Annotated[
    PositioningWirelessDeviceStatistics | str, open_enum_validator(PositioningWirelessDeviceStatistics)
]
