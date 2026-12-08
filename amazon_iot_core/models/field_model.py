from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_io_t_indexing_api import TypeAwsIoTIndexingApiOrStr


class FieldModel(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the field."""

    type_: Optional[TypeAwsIoTIndexingApiOrStr] = Field(default=UNSET, alias="type")
    """The data type of the field."""


class FieldModelDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[TypeAwsIoTIndexingApiOrStr]
