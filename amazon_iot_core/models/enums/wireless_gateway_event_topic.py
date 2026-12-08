from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessGatewayEventTopic(str, Enum):
    """Denotes whether the wireless gateway connection status event topic is enabled or disabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


WirelessGatewayEventTopicOrStr: TypeAlias = Annotated[
    WirelessGatewayEventTopic | str, open_enum_validator(WirelessGatewayEventTopic)
]
