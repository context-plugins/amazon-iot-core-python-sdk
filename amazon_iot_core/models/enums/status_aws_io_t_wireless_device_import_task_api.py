from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTWirelessDeviceImportTaskApi(str, Enum):
    """The import task status."""

    INITIALIZING = "INITIALIZING"
    INITIALIZED = "INITIALIZED"
    PENDING = "PENDING"
    COMPLETE = "COMPLETE"
    FAILED = "FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAwsIoTWirelessDeviceImportTaskApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTWirelessDeviceImportTaskApi | str, open_enum_validator(StatusAwsIoTWirelessDeviceImportTaskApi)
]
