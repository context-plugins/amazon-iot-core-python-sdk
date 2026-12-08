from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NewAutoRegistrationStatus(str, Enum):
    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


NewAutoRegistrationStatusOrStr: TypeAlias = Annotated[
    NewAutoRegistrationStatus | str, open_enum_validator(NewAutoRegistrationStatus)
]
