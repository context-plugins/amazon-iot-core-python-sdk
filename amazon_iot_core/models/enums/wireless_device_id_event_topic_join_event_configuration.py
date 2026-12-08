from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessDeviceIdEventTopicJoinEventConfiguration(str, Enum):
    """Denotes whether the wireless device ID join event topic is enabled or disabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


WirelessDeviceIdEventTopicJoinEventConfigurationOrStr: TypeAlias = Annotated[
    WirelessDeviceIdEventTopicJoinEventConfiguration | str,
    open_enum_validator(WirelessDeviceIdEventTopicJoinEventConfiguration),
]
