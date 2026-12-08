from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeVariantUnjwsy(str, Enum):
    WIRELESS_DEVICE = "WirelessDevice"
    WIRELESS_GATEWAY = "WirelessGateway"

    __str__ = str.__str__


ResourceTypeVariantUnjwsyOrStr: TypeAlias = Annotated[
    ResourceTypeVariantUnjwsy | str, open_enum_validator(ResourceTypeVariantUnjwsy)
]
