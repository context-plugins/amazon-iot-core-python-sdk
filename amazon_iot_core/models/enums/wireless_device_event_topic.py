from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessDeviceEventTopic(str, Enum):
    """Denotes whether the wireless device join event topic is enabled or disabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


WirelessDeviceEventTopicOrStr: TypeAlias = Annotated[
    WirelessDeviceEventTopic | str, open_enum_validator(WirelessDeviceEventTopic)
]
