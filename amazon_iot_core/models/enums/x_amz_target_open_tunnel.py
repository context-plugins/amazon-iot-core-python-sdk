from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetOpenTunnel(str, Enum):
    IO_T_SECURED_TUNNELING_OPEN_TUNNEL = "IoTSecuredTunneling.OpenTunnel"

    __str__ = str.__str__


XAmzTargetOpenTunnelOrStr: TypeAlias = Annotated[XAmzTargetOpenTunnel | str, open_enum_validator(XAmzTargetOpenTunnel)]
