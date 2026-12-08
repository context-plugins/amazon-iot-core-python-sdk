from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTAuthorizerApi(str, Enum):
    """The status of the authorizer."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAwsIoTAuthorizerApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTAuthorizerApi | str, open_enum_validator(StatusAwsIoTAuthorizerApi)
]
