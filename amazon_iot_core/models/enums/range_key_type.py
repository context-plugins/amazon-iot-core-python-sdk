from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RangeKeyType(str, Enum):
    """The range key type. Valid values are "STRING" or "NUMBER"
    """

    STRING = "STRING"
    NUMBER = "NUMBER"

    __str__ = str.__str__


RangeKeyTypeOrStr: TypeAlias = Annotated[RangeKeyType | str, open_enum_validator(RangeKeyType)]
