from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsIoTTagsApi(str, Enum):
    IO_T_SECURED_TUNNELING_LIST_TAGS_FOR_RESOURCE = "IoTSecuredTunneling.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetAwsIoTTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsIoTTagsApi | str, open_enum_validator(XAmzTargetAwsIoTTagsApi)
]
