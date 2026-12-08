from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListAuthorizers(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusListAuthorizersOrStr: TypeAlias = Annotated[
    StatusListAuthorizers | str, open_enum_validator(StatusListAuthorizers)
]
