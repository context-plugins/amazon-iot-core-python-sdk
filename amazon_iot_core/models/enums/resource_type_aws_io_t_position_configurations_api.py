from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeAwsIoTPositionConfigurationsApi(str, Enum):
    """Resource type of the resource for the position configuration."""

    WIRELESS_DEVICE = "WirelessDevice"
    WIRELESS_GATEWAY = "WirelessGateway"

    __str__ = str.__str__


ResourceTypeAwsIoTPositionConfigurationsApiOrStr: TypeAlias = Annotated[
    ResourceTypeAwsIoTPositionConfigurationsApi | str, open_enum_validator(ResourceTypeAwsIoTPositionConfigurationsApi)
]
