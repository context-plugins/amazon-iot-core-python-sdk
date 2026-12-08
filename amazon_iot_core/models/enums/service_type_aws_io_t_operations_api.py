from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceTypeAwsIoTOperationsApi(str, Enum):
    """The endpoint's service type."""

    CUPS = "CUPS"
    LNS = "LNS"

    __str__ = str.__str__


ServiceTypeAwsIoTOperationsApiOrStr: TypeAlias = Annotated[
    ServiceTypeAwsIoTOperationsApi | str, open_enum_validator(ServiceTypeAwsIoTOperationsApi)
]
