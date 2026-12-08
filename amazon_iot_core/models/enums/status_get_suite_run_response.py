from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetSuiteRunResponse(str, Enum):
    """Status for the test suite run."""

    PASS = "PASS"
    FAIL = "FAIL"
    CANCELED = "CANCELED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    PASS_WITH_WARNINGS = "PASS_WITH_WARNINGS"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusGetSuiteRunResponseOrStr: TypeAlias = Annotated[
    StatusGetSuiteRunResponse | str, open_enum_validator(StatusGetSuiteRunResponse)
]
