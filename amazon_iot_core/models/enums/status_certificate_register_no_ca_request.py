from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCertificateRegisterNoCaRequest(str, Enum):
    """The status of the register certificate request."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    REVOKED = "REVOKED"
    PENDING_TRANSFER = "PENDING_TRANSFER"
    REGISTER_INACTIVE = "REGISTER_INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


StatusCertificateRegisterNoCaRequestOrStr: TypeAlias = Annotated[
    StatusCertificateRegisterNoCaRequest | str, open_enum_validator(StatusCertificateRegisterNoCaRequest)
]
