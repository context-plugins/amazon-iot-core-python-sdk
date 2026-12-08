from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DomainType(str, Enum):
    """The type of the domain."""

    ENDPOINT = "ENDPOINT"
    AWS_MANAGED = "AWS_MANAGED"
    CUSTOMER_MANAGED = "CUSTOMER_MANAGED"

    __str__ = str.__str__


DomainTypeOrStr: TypeAlias = Annotated[DomainType | str, open_enum_validator(DomainType)]
