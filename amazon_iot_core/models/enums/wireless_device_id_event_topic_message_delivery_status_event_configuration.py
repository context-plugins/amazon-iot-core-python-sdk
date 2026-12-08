from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessDeviceIdEventTopicMessageDeliveryStatusEventConfiguration(str, Enum):
    """Denotes whether the wireless device ID message delivery status event topic is enabled or disabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


WirelessDeviceIdEventTopicMessageDeliveryStatusEventConfigurationOrStr: TypeAlias = Annotated[
    WirelessDeviceIdEventTopicMessageDeliveryStatusEventConfiguration | str,
    open_enum_validator(WirelessDeviceIdEventTopicMessageDeliveryStatusEventConfiguration),
]
