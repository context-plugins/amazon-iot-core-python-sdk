from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTVersionsApi(str, Enum):
    """The status of the package version. For more information, see Package version lifecycle."""

    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


StatusAwsIoTVersionsApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTVersionsApi | str, open_enum_validator(StatusAwsIoTVersionsApi)
]
