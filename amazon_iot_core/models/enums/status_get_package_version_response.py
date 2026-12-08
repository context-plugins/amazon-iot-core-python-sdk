from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetPackageVersionResponse(str, Enum):
    """The status associated to the package version. For more information, see Package version lifecycle."""

    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


StatusGetPackageVersionResponseOrStr: TypeAlias = Annotated[
    StatusGetPackageVersionResponse | str, open_enum_validator(StatusGetPackageVersionResponse)
]
