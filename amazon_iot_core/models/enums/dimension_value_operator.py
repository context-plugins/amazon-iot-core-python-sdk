from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DimensionValueOperator(str, Enum):
    IN = "IN"
    NOT_IN = "NOT_IN"

    __str__ = str.__str__


DimensionValueOperatorOrStr: TypeAlias = Annotated[
    DimensionValueOperator | str, open_enum_validator(DimensionValueOperator)
]
