from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BehaviorCriteriaType(str, Enum):
    STATIC = "STATIC"
    STATISTICAL = "STATISTICAL"
    MACHINE_LEARNING = "MACHINE_LEARNING"

    __str__ = str.__str__


BehaviorCriteriaTypeOrStr: TypeAlias = Annotated[BehaviorCriteriaType | str, open_enum_validator(BehaviorCriteriaType)]
