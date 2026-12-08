from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsIoTPositionConfigurationsApi(str, Enum):
    """The type of positioning solver used."""

    GNSS = "GNSS"

    __str__ = str.__str__


TypeAwsIoTPositionConfigurationsApiOrStr: TypeAlias = Annotated[
    TypeAwsIoTPositionConfigurationsApi | str, open_enum_validator(TypeAwsIoTPositionConfigurationsApi)
]
