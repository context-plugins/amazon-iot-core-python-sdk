from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetSelectionAwsIoTOtaUpdatesApi(str, Enum):
    """Specifies whether the OTA update will continue to run (CONTINUOUS), or will be complete after all those things
    specified as targets have completed the OTA update (SNAPSHOT). If continuous, the OTA update may also be run on a
    thing when a change is detected in a target. For example, an OTA update will run on a thing when the thing is added
    to a target group, even after the OTA update was completed by all things originally in the group."""

    CONTINUOUS = "CONTINUOUS"
    SNAPSHOT = "SNAPSHOT"

    __str__ = str.__str__


TargetSelectionAwsIoTOtaUpdatesApiOrStr: TypeAlias = Annotated[
    TargetSelectionAwsIoTOtaUpdatesApi | str, open_enum_validator(TargetSelectionAwsIoTOtaUpdatesApi)
]
