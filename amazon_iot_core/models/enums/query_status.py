from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QueryStatus(str, Enum):
    """The status of the summary metric query result."""

    SUCCEEDED = "Succeeded"
    FAILED = "Failed"

    __str__ = str.__str__


QueryStatusOrStr: TypeAlias = Annotated[QueryStatus | str, open_enum_validator(QueryStatus)]
