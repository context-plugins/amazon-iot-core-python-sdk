from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTCacertificatesApi(str, Enum):
    """The status of the CA certificate. The status value REGISTER_INACTIVE is deprecated and should not be used."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAwsIoTCacertificatesApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTCacertificatesApi | str, open_enum_validator(StatusAwsIoTCacertificatesApi)
]
