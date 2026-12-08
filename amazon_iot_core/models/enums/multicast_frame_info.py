from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MulticastFrameInfo(str, Enum):
    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


MulticastFrameInfoOrStr: TypeAlias = Annotated[MulticastFrameInfo | str, open_enum_validator(MulticastFrameInfo)]
