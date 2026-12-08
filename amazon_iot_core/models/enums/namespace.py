from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Namespace(str, Enum):
    """The namespace of the command."""

    AWS_IO_T = "AWS-IoT"
    AWS_IO_T_FLEET_WISE = "AWS-IoT-FleetWise"

    __str__ = str.__str__


NamespaceOrStr: TypeAlias = Annotated[Namespace | str, open_enum_validator(Namespace)]
