from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrderAwsIoTCommandsApi(str, Enum):
    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"

    __str__ = str.__str__


SortOrderAwsIoTCommandsApiOrStr: TypeAlias = Annotated[
    SortOrderAwsIoTCommandsApi | str, open_enum_validator(SortOrderAwsIoTCommandsApi)
]
