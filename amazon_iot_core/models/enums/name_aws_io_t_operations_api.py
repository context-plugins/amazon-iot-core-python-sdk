from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NameAwsIoTOperationsApi(str, Enum):
    """The name of the dimension."""

    DEVICE_ID = "DeviceId"
    GATEWAY_ID = "GatewayId"

    __str__ = str.__str__


NameAwsIoTOperationsApiOrStr: TypeAlias = Annotated[
    NameAwsIoTOperationsApi | str, open_enum_validator(NameAwsIoTOperationsApi)
]
