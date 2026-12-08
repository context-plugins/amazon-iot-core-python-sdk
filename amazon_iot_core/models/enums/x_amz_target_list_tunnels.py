from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTunnels(str, Enum):
    IO_T_SECURED_TUNNELING_LIST_TUNNELS = "IoTSecuredTunneling.ListTunnels"

    __str__ = str.__str__


XAmzTargetListTunnelsOrStr: TypeAlias = Annotated[
    XAmzTargetListTunnels | str, open_enum_validator(XAmzTargetListTunnels)
]
