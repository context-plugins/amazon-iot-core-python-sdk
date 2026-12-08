from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTSuiterunsApi(str, Enum):
    """Provides the test case run status. Status is one of the following: PASS: Test passed. FAIL: Test failed. PENDING:
    Test has not started running but is scheduled. RUNNING: Test is running. STOPPING: Test is performing cleanup steps.
    You will see this status only if you stop a suite run. STOPPED Test is stopped. You will see this status only if you
    stop a suite run. PASS_WITH_WARNINGS: Test passed with warnings. ERORR: Test faced an error when running due to an
    internal issue."""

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


StatusAwsIoTSuiterunsApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTSuiterunsApi | str, open_enum_validator(StatusAwsIoTSuiterunsApi)
]
