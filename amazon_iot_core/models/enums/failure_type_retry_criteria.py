from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureTypeRetryCriteria(str, Enum):
    """The type of job execution failures that can initiate a job retry."""

    FAILED = "FAILED"
    TIMED_OUT = "TIMED_OUT"
    ALL = "ALL"

    __str__ = str.__str__


FailureTypeRetryCriteriaOrStr: TypeAlias = Annotated[
    FailureTypeRetryCriteria | str, open_enum_validator(FailureTypeRetryCriteria)
]
