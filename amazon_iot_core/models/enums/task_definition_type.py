from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskDefinitionType(str, Enum):
    UPDATE = "UPDATE"

    __str__ = str.__str__


TaskDefinitionTypeOrStr: TypeAlias = Annotated[TaskDefinitionType | str, open_enum_validator(TaskDefinitionType)]
