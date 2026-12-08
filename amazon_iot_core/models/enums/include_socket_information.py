from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludeSocketInformation(str, Enum):
    GET_THING_CONNECTIVITY_DATA = "GET_THING_CONNECTIVITY_DATA"

    __str__ = str.__str__


IncludeSocketInformationOrStr: TypeAlias = Annotated[
    IncludeSocketInformation | str, open_enum_validator(IncludeSocketInformation)
]
