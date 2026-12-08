from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


NewStatusOrStr: TypeAlias = Annotated[NewStatus | str, open_enum_validator(NewStatus)]
