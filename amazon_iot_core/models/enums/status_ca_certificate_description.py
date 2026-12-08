from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCaCertificateDescription(str, Enum):
    """The status of a CA certificate."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusCaCertificateDescriptionOrStr: TypeAlias = Annotated[
    StatusCaCertificateDescription | str, open_enum_validator(StatusCaCertificateDescription)
]
