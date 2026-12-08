from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventWirelessDeviceEventLogOption(str, Enum):
    JOIN = "Join"
    REJOIN = "Rejoin"
    UPLINK_DATA = "Uplink_Data"
    DOWNLINK_DATA = "Downlink_Data"
    REGISTRATION = "Registration"

    __str__ = str.__str__


EventWirelessDeviceEventLogOptionOrStr: TypeAlias = Annotated[
    EventWirelessDeviceEventLogOption | str, open_enum_validator(EventWirelessDeviceEventLogOption)
]
