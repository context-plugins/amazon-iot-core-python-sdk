from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_aws_io_t_dimensions_api import TypeAwsIoTDimensionsApiOrStr


class UpdateDimensionResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """A unique identifier for the dimension."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN)of the created dimension."""

    type_: Optional[TypeAwsIoTDimensionsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of the dimension."""

    string_values: Optional[list[str]] = Field(default=UNSET, alias="stringValues")
    """The value or list of values used to scope the dimension. For example, for topic filters, this is the pattern used
    to match the MQTT topic name."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date and time, in milliseconds since epoch, when the dimension was initially created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time, in milliseconds since epoch, when the dimension was most recently updated."""


class UpdateDimensionResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    type_: NotRequired[TypeAwsIoTDimensionsApiOrStr]
    string_values: NotRequired[list[str]]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
