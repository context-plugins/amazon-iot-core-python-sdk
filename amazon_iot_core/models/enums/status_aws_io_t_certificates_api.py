from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTCertificatesApi(str, Enum):
    """The status of the certificate. The status value REGISTER_INACTIVE is deprecated and should not be used."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    REVOKED = "REVOKED"
    PENDING_TRANSFER = "PENDING_TRANSFER"
    REGISTER_INACTIVE = "REGISTER_INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


StatusAwsIoTCertificatesApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTCertificatesApi | str, open_enum_validator(StatusAwsIoTCertificatesApi)
]
