from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsIoTDimensionsApi(str, Enum):
    """The type of the dimension."""

    TOPIC_FILTER = "TOPIC_FILTER"

    __str__ = str.__str__


TypeAwsIoTDimensionsApiOrStr: TypeAlias = Annotated[
    TypeAwsIoTDimensionsApi | str, open_enum_validator(TypeAwsIoTDimensionsApi)
]
