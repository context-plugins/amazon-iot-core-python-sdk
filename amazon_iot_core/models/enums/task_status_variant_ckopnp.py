from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskStatusVariantCkopnp(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    CANCELED = "CANCELED"

    __str__ = str.__str__


TaskStatusVariantCkopnpOrStr: TypeAlias = Annotated[
    TaskStatusVariantCkopnp | str, open_enum_validator(TaskStatusVariantCkopnp)
]
