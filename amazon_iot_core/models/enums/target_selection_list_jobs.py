from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetSelectionListJobs(str, Enum):
    CONTINUOUS = "CONTINUOUS"
    SNAPSHOT = "SNAPSHOT"

    __str__ = str.__str__


TargetSelectionListJobsOrStr: TypeAlias = Annotated[
    TargetSelectionListJobs | str, open_enum_validator(TargetSelectionListJobs)
]
