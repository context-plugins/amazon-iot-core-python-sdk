from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingPrincipalTypeVariantDzwner(str, Enum):
    EXCLUSIVE_THING = "EXCLUSIVE_THING"
    NON_EXCLUSIVE_THING = "NON_EXCLUSIVE_THING"

    __str__ = str.__str__


ThingPrincipalTypeVariantDzwnerOrStr: TypeAlias = Annotated[
    ThingPrincipalTypeVariantDzwner | str, open_enum_validator(ThingPrincipalTypeVariantDzwner)
]
