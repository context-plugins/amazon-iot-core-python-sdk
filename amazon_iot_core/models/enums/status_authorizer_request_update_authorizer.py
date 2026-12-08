from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAuthorizerRequestUpdateAuthorizer(str, Enum):
    """The status of the update authorizer request."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusAuthorizerRequestUpdateAuthorizerOrStr: TypeAlias = Annotated[
    StatusAuthorizerRequestUpdateAuthorizer | str, open_enum_validator(StatusAuthorizerRequestUpdateAuthorizer)
]
