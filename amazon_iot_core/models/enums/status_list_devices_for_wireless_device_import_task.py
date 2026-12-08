from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListDevicesForWirelessDeviceImportTask(str, Enum):
    INITIALIZED = "INITIALIZED"
    PENDING = "PENDING"
    ONBOARDED = "ONBOARDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusListDevicesForWirelessDeviceImportTaskOrStr: TypeAlias = Annotated[
    StatusListDevicesForWirelessDeviceImportTask | str,
    open_enum_validator(StatusListDevicesForWirelessDeviceImportTask),
]
