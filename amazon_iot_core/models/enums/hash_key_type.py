from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HashKeyType(str, Enum):
    """The hash key type. Valid values are "STRING" or "NUMBER"
    """

    STRING = "STRING"
    NUMBER = "NUMBER"

    __str__ = str.__str__


HashKeyTypeOrStr: TypeAlias = Annotated[HashKeyType | str, open_enum_validator(HashKeyType)]
