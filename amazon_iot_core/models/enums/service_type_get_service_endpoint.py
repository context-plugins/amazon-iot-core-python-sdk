from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceTypeGetServiceEndpoint(str, Enum):
    CUPS = "CUPS"
    LNS = "LNS"

    __str__ = str.__str__


ServiceTypeGetServiceEndpointOrStr: TypeAlias = Annotated[
    ServiceTypeGetServiceEndpoint | str, open_enum_validator(ServiceTypeGetServiceEndpoint)
]
