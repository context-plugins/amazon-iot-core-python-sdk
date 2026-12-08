from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OtaUpdateStatusOtaUpdateInfo(str, Enum):
    """The status of the OTA update."""

    CREATE_PENDING = "CREATE_PENDING"
    CREATE_IN_PROGRESS = "CREATE_IN_PROGRESS"
    CREATE_COMPLETE = "CREATE_COMPLETE"
    CREATE_FAILED = "CREATE_FAILED"
    DELETE_IN_PROGRESS = "DELETE_IN_PROGRESS"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


OtaUpdateStatusOtaUpdateInfoOrStr: TypeAlias = Annotated[
    OtaUpdateStatusOtaUpdateInfo | str, open_enum_validator(OtaUpdateStatusOtaUpdateInfo)
]
