from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeAwsIoTOperationsApi(str, Enum):
    WIRELESS_DEVICE = "WirelessDevice"
    WIRELESS_GATEWAY = "WirelessGateway"

    __str__ = str.__str__


ResourceTypeAwsIoTOperationsApiOrStr: TypeAlias = Annotated[
    ResourceTypeAwsIoTOperationsApi | str, open_enum_validator(ResourceTypeAwsIoTOperationsApi)
]
