from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingPrincipalTypeListThingPrincipalsV2(str, Enum):
    EXCLUSIVE_THING = "EXCLUSIVE_THING"
    NON_EXCLUSIVE_THING = "NON_EXCLUSIVE_THING"

    __str__ = str.__str__


ThingPrincipalTypeListThingPrincipalsV2OrStr: TypeAlias = Annotated[
    ThingPrincipalTypeListThingPrincipalsV2 | str, open_enum_validator(ThingPrincipalTypeListThingPrincipalsV2)
]
