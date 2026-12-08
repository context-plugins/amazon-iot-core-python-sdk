from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DlClass(str, Enum):
    CLASS_B = "ClassB"
    CLASS_C = "ClassC"

    __str__ = str.__str__


DlClassOrStr: TypeAlias = Annotated[DlClass | str, open_enum_validator(DlClass)]
