from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReportTypeListThingRegistrationTaskReports(str, Enum):
    ERRORS = "ERRORS"
    RESULTS = "RESULTS"

    __str__ = str.__str__


ReportTypeListThingRegistrationTaskReportsOrStr: TypeAlias = Annotated[
    ReportTypeListThingRegistrationTaskReports | str, open_enum_validator(ReportTypeListThingRegistrationTaskReports)
]
