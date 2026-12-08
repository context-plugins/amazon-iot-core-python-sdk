from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SolverType(str, Enum):
    """The type of solver used to identify the position of the resource."""

    GNSS = "GNSS"

    __str__ = str.__str__


SolverTypeOrStr: TypeAlias = Annotated[SolverType | str, open_enum_validator(SolverType)]
