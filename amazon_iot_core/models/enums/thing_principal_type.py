from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ThingPrincipalType(str, Enum):
    """The type of the relation you want to specify when you attach a principal to a thing. The value defaults to
    NON_EXCLUSIVE_THING. EXCLUSIVE_THING - Attaches the specified principal to the specified thing, exclusively. The
    thing will be the only thing that’s attached to the principal. NON_EXCLUSIVE_THING - Attaches the specified
    principal to the specified thing. Multiple things can be attached to the principal."""

    EXCLUSIVE_THING = "EXCLUSIVE_THING"
    NON_EXCLUSIVE_THING = "NON_EXCLUSIVE_THING"

    __str__ = str.__str__


ThingPrincipalTypeOrStr: TypeAlias = Annotated[ThingPrincipalType | str, open_enum_validator(ThingPrincipalType)]
