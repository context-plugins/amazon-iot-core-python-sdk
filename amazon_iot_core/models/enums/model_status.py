from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ModelStatus(str, Enum):
    """The status of the behavior model."""

    PENDING_BUILD = "PENDING_BUILD"
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"

    __str__ = str.__str__


ModelStatusOrStr: TypeAlias = Annotated[ModelStatus | str, open_enum_validator(ModelStatus)]
