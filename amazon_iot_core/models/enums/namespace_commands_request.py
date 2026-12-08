from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NamespaceCommandsRequest(str, Enum):
    """The namespace of the command. The MQTT reserved topics and validations will be used for command executions
    according to the namespace setting."""

    AWS_IO_T = "AWS-IoT"
    AWS_IO_T_FLEET_WISE = "AWS-IoT-FleetWise"

    __str__ = str.__str__


NamespaceCommandsRequestOrStr: TypeAlias = Annotated[
    NamespaceCommandsRequest | str, open_enum_validator(NamespaceCommandsRequest)
]
