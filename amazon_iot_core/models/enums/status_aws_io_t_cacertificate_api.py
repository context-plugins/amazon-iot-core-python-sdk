from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTCacertificateApi(str, Enum):
    """The status of a CA certificate."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAwsIoTCacertificateApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTCacertificateApi | str, open_enum_validator(StatusAwsIoTCacertificateApi)
]
