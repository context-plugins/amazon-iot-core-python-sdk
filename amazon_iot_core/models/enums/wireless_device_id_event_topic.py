from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessDeviceIdEventTopic(str, Enum):
    """Denotes whether the wireless device ID device registration state event topic is enabled or disabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


WirelessDeviceIdEventTopicOrStr: TypeAlias = Annotated[
    WirelessDeviceIdEventTopic | str, open_enum_validator(WirelessDeviceIdEventTopic)
]
