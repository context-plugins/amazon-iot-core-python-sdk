from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class WirelessGatewayIdEventTopic(str, Enum):
    """Denotes whether the wireless gateway ID connection status event topic is enabled or disabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


WirelessGatewayIdEventTopicOrStr: TypeAlias = Annotated[
    WirelessGatewayIdEventTopic | str, open_enum_validator(WirelessGatewayIdEventTopic)
]
