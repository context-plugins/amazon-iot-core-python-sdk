from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTFuotaTasksApi(str, Enum):
    PENDING = "Pending"
    FUOTA_SESSION_WAITING = "FuotaSession_Waiting"
    IN_FUOTA_SESSION = "In_FuotaSession"
    FUOTA_DONE = "FuotaDone"
    DELETE_WAITING = "Delete_Waiting"

    __str__ = str.__str__


StatusAwsIoTFuotaTasksApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTFuotaTasksApi | str, open_enum_validator(StatusAwsIoTFuotaTasksApi)
]
