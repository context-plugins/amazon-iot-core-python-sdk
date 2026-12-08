from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRotateTunnelAccessToken(str, Enum):
    IO_T_SECURED_TUNNELING_ROTATE_TUNNEL_ACCESS_TOKEN = "IoTSecuredTunneling.RotateTunnelAccessToken"

    __str__ = str.__str__


XAmzTargetRotateTunnelAccessTokenOrStr: TypeAlias = Annotated[
    XAmzTargetRotateTunnelAccessToken | str, open_enum_validator(XAmzTargetRotateTunnelAccessToken)
]
