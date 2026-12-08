from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessDeviceIdEventTopicProximityEventConfiguration(str, Enum):
    """Denotes whether the wireless device ID proximity event topic is enabled or disabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


WirelessDeviceIdEventTopicProximityEventConfigurationOrStr: TypeAlias = Annotated[
    WirelessDeviceIdEventTopicProximityEventConfiguration | str,
    open_enum_validator(WirelessDeviceIdEventTopicProximityEventConfiguration),
]
