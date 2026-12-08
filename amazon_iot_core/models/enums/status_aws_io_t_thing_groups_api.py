from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsIoTThingGroupsApi(str, Enum):
    """The dynamic thing group status."""

    ACTIVE = "ACTIVE"
    BUILDING = "BUILDING"
    REBUILDING = "REBUILDING"

    __str__ = str.__str__


StatusAwsIoTThingGroupsApiOrStr: TypeAlias = Annotated[
    StatusAwsIoTThingGroupsApi | str, open_enum_validator(StatusAwsIoTThingGroupsApi)
]
