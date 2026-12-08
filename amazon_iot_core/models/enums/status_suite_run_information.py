from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSuiteRunInformation(str, Enum):
    """Status of the suite run."""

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


StatusSuiteRunInformationOrStr: TypeAlias = Annotated[
    StatusSuiteRunInformation | str, open_enum_validator(StatusSuiteRunInformation)
]
