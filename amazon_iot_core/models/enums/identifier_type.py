from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IdentifierType(str, Enum):
    PARTNER_ACCOUNT_ID = "PartnerAccountId"
    DEV_EUI = "DevEui"
    GATEWAY_EUI = "GatewayEui"
    WIRELESS_DEVICE_ID = "WirelessDeviceId"
    WIRELESS_GATEWAY_ID = "WirelessGatewayId"

    __str__ = str.__str__


IdentifierTypeOrStr: TypeAlias = Annotated[IdentifierType | str, open_enum_validator(IdentifierType)]
