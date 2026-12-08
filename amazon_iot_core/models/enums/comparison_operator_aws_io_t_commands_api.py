from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComparisonOperatorAwsIoTCommandsApi(str, Enum):
    """The comparison operator for the command parameter. IN_RANGE, and NOT_IN_RANGE operators include boundary
    values."""

    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"
    LESS_THAN = "LESS_THAN"
    LESS_THAN_EQUALS = "LESS_THAN_EQUALS"
    GREATER_THAN = "GREATER_THAN"
    GREATER_THAN_EQUALS = "GREATER_THAN_EQUALS"
    IN_SET = "IN_SET"
    NOT_IN_SET = "NOT_IN_SET"
    IN_RANGE = "IN_RANGE"
    NOT_IN_RANGE = "NOT_IN_RANGE"

    __str__ = str.__str__


ComparisonOperatorAwsIoTCommandsApiOrStr: TypeAlias = Annotated[
    ComparisonOperatorAwsIoTCommandsApi | str, open_enum_validator(ComparisonOperatorAwsIoTCommandsApi)
]
