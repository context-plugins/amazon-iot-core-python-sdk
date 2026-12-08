from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GatewayEuiEventTopic(str, Enum):
    """Denotes whether the gateway EUI connection status event topic is enabled or disabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


GatewayEuiEventTopicOrStr: TypeAlias = Annotated[GatewayEuiEventTopic | str, open_enum_validator(GatewayEuiEventTopic)]
