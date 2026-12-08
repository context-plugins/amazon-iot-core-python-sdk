from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DownlinkMode(str, Enum):
    """Indicates whether to send the downlink message in sequential mode or concurrent mode, or to use only the chosen
    gateways from the previous uplink message transmission."""

    SEQUENTIAL = "SEQUENTIAL"
    CONCURRENT = "CONCURRENT"
    USING_UPLINK_GATEWAY = "USING_UPLINK_GATEWAY"

    __str__ = str.__str__


DownlinkModeOrStr: TypeAlias = Annotated[DownlinkMode | str, open_enum_validator(DownlinkMode)]
