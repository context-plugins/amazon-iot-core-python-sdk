from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTPositionConfigurationsApi(str, Enum):
    """The status indicating whether the solver is enabled."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


StatusAwsIoTPositionConfigurationsApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTPositionConfigurationsApi | str, open_enum_validator(StatusAwsIoTPositionConfigurationsApi)
]
