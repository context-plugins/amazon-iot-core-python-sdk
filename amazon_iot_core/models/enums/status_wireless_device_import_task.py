from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusWirelessDeviceImportTask(str, Enum):
    """The status information of the wireless device import task."""

    INITIALIZING = "INITIALIZING"
    INITIALIZED = "INITIALIZED"
    PENDING = "PENDING"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusWirelessDeviceImportTaskOrStr: TypeAlias = Annotated[
    StatusWirelessDeviceImportTask | str, open_enum_validator(StatusWirelessDeviceImportTask)
]
