from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SortOrder(str, Enum):
    """Specify whether to list the command executions that were created in the ascending or descending order. By
    default, the API returns all commands in the descending order based on the start time or completion time of the
    executions, that are determined by the startTimeFilter and completeTimeFilter parameters."""

    ASCENDING = "ASCENDING"
    DESCENDING = "DESCENDING"

    __str__ = str.__str__


SortOrderOrStr: TypeAlias = Annotated[SortOrder | str, open_enum_validator(SortOrder)]
