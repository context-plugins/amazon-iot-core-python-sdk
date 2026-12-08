from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceDefenderIndexingMode(str, Enum):
    """Device Defender indexing mode. Valid values are: VIOLATIONS – Your thing index contains Device Defender
    violations. To enable Device Defender indexing, deviceDefenderIndexingMode must not be set to OFF. OFF - Device
    Defender indexing is disabled. For more information about Device Defender violations, see Device Defender Detect."""

    OFF = "OFF"
    VIOLATIONS = "VIOLATIONS"

    __str__ = str.__str__


DeviceDefenderIndexingModeOrStr: TypeAlias = Annotated[
    DeviceDefenderIndexingMode | str, open_enum_validator(DeviceDefenderIndexingMode)
]
