from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListPackageVersions(str, Enum):
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


StatusListPackageVersionsOrStr: TypeAlias = Annotated[
    StatusListPackageVersions | str, open_enum_validator(StatusListPackageVersions)
]
