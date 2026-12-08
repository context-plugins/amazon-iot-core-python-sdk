from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCertificateRegisterRequest(str, Enum):
    """The status of the register certificate request. Valid values that you can use include ACTIVE, INACTIVE, and
    REVOKED."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    REVOKED = "REVOKED"
    PENDING_TRANSFER = "PENDING_TRANSFER"
    REGISTER_INACTIVE = "REGISTER_INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


StatusCertificateRegisterRequestOrStr: TypeAlias = Annotated[
    StatusCertificateRegisterRequest | str, open_enum_validator(StatusCertificateRegisterRequest)
]
