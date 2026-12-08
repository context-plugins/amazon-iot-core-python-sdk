from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAuthorizerRequest(str, Enum):
    """The status of the create authorizer request."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAuthorizerRequestOrStr: TypeAlias = Annotated[
    StatusAuthorizerRequest | str, open_enum_validator(StatusAuthorizerRequest)
]
