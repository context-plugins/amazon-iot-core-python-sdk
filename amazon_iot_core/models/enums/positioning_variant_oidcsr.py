from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PositioningVariantOidcsr(str, Enum):
    """The integration status of the Device Location feature for Sidewalk devices."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


PositioningVariantOidcsrOrStr: TypeAlias = Annotated[
    PositioningVariantOidcsr | str, open_enum_validator(PositioningVariantOidcsr)
]
