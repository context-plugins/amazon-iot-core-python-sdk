from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SolverProvider(str, Enum):
    """The vendor of the positioning solver."""

    SEMTECH = "Semtech"

    __str__ = str.__str__


SolverProviderOrStr: TypeAlias = Annotated[SolverProvider | str, open_enum_validator(SolverProvider)]
