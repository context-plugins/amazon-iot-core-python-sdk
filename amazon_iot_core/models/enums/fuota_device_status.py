from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FuotaDeviceStatus(str, Enum):
    INITIAL = "Initial"
    PACKAGE_NOT_SUPPORTED = "Package_Not_Supported"
    FRAG_ALGO_UNSUPPORTED = "FragAlgo_unsupported"
    NOT_ENOUGH_MEMORY = "Not_enough_memory"
    FRAG_INDEX_UNSUPPORTED = "FragIndex_unsupported"
    WRONG_DESCRIPTOR = "Wrong_descriptor"
    SESSION_CNT_REPLAY = "SessionCnt_replay"
    MISSING_FRAG = "MissingFrag"
    MEMORY_ERROR = "MemoryError"
    MIC_ERROR = "MICError"
    SUCCESSFUL = "Successful"
    DEVICE_EXIST_IN_CONFLICT_FUOTA_TASK = "Device_exist_in_conflict_fuota_task"

    __str__ = str.__str__


FuotaDeviceStatusOrStr: TypeAlias = Annotated[FuotaDeviceStatus | str, open_enum_validator(FuotaDeviceStatus)]
