from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetSelection(str, Enum):
    """Specifies whether the job will continue to run (CONTINUOUS), or will be complete after all those things specified
    as targets have completed the job (SNAPSHOT). If continuous, the job may also be run on a thing when a change is
    detected in a target. For example, a job will run on a device when the thing representing the device is added to a
    target group, even after the job was completed by all things originally in the group. We recommend that you use
    continuous jobs instead of snapshot jobs for dynamic thing group targets. By using continuous jobs, devices that
    join the group receive the job ex"""

    CONTINUOUS = "CONTINUOUS"
    SNAPSHOT = "SNAPSHOT"

    __str__ = str.__str__


TargetSelectionOrStr: TypeAlias = Annotated[TargetSelection | str, open_enum_validator(TargetSelection)]
