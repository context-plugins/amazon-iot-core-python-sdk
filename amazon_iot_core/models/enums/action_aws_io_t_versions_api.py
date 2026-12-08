from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAwsIoTVersionsApi(str, Enum):
    """The status that the package version should be assigned. For more information, see Package version lifecycle."""

    PUBLISH = "PUBLISH"
    DEPRECATE = "DEPRECATE"

    __str__ = str.__str__


ActionAwsIoTVersionsApiOrStr: TypeAlias = Annotated[
    ActionAwsIoTVersionsApi | str, open_enum_validator(ActionAwsIoTVersionsApi)
]
