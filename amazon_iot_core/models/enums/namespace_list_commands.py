from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NamespaceListCommands(str, Enum):
    AWS_IO_T = "AWS-IoT"
    AWS_IO_T_FLEET_WISE = "AWS-IoT-FleetWise"

    __str__ = str.__str__


NamespaceListCommandsOrStr: TypeAlias = Annotated[
    NamespaceListCommands | str, open_enum_validator(NamespaceListCommands)
]
