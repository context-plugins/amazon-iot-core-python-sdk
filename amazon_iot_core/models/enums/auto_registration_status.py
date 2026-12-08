from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoRegistrationStatus(str, Enum):
    """Whether the CA certificate configured for auto registration of device certificates. Valid values are "ENABLE" and
    "DISABLE"
    """

    ENABLE = "ENABLE"
    DISABLE = "DISABLE"

    __str__ = str.__str__


AutoRegistrationStatusOrStr: TypeAlias = Annotated[
    AutoRegistrationStatus | str, open_enum_validator(AutoRegistrationStatus)
]
