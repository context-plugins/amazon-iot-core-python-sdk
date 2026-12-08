from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PartnerType(str, Enum):
    SIDEWALK = "Sidewalk"

    __str__ = str.__str__


PartnerTypeOrStr: TypeAlias = Annotated[PartnerType | str, open_enum_validator(PartnerType)]
