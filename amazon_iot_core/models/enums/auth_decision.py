from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthDecision(str, Enum):
    """The final authorization decision of this scenario. Multiple statements are taken into account when determining
    the authorization decision. An explicit deny statement can override multiple allow statements."""

    ALLOWED = "ALLOWED"
    EXPLICIT_DENY = "EXPLICIT_DENY"
    IMPLICIT_DENY = "IMPLICIT_DENY"

    __str__ = str.__str__


AuthDecisionOrStr: TypeAlias = Annotated[AuthDecision | str, open_enum_validator(AuthDecision)]
