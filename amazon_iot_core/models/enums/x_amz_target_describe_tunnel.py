from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTunnel(str, Enum):
    IO_T_SECURED_TUNNELING_DESCRIBE_TUNNEL = "IoTSecuredTunneling.DescribeTunnel"

    __str__ = str.__str__


XAmzTargetDescribeTunnelOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTunnel | str, open_enum_validator(XAmzTargetDescribeTunnel)
]
