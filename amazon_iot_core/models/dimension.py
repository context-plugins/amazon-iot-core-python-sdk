from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name_aws_io_t_operations_api import NameAwsIoTOperationsApiOrStr


class Dimension(SdkBaseModel):
    name: Optional[NameAwsIoTOperationsApiOrStr] = UNSET
    """The name of the dimension."""

    value: Optional[str] = UNSET
    """The dimension's value."""


class DimensionDict(TypedDict):
    name: NotRequired[NameAwsIoTOperationsApiOrStr]
    value: NotRequired[str]
