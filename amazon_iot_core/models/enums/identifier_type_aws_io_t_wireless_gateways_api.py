from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentifierTypeAwsIoTWirelessGatewaysApi(str, Enum):
    GATEWAY_EUI = "GatewayEui"
    WIRELESS_GATEWAY_ID = "WirelessGatewayId"
    THING_NAME = "ThingName"

    __str__ = str.__str__


IdentifierTypeAwsIoTWirelessGatewaysApiOrStr: TypeAlias = Annotated[
    IdentifierTypeAwsIoTWirelessGatewaysApi | str, open_enum_validator(IdentifierTypeAwsIoTWirelessGatewaysApi)
]
