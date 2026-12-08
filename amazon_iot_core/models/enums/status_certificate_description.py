from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCertificateDescription(str, Enum):
    """The status of the certificate."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    REVOKED = "REVOKED"
    PENDING_TRANSFER = "PENDING_TRANSFER"
    REGISTER_INACTIVE = "REGISTER_INACTIVE"
    PENDING_ACTIVATION = "PENDING_ACTIVATION"

    __str__ = str.__str__


StatusCertificateDescriptionOrStr: TypeAlias = Annotated[
    StatusCertificateDescription | str, open_enum_validator(StatusCertificateDescription)
]
