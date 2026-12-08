from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_aws_io_t_dimensions_api import TypeAwsIoTDimensionsApiOrStr


class DescribeDimensionResponse(SdkBaseModel):
    name: Optional[str] = UNSET
    """The unique identifier for the dimension."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) for the dimension."""

    type_: Optional[TypeAwsIoTDimensionsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of the dimension."""

    string_values: Optional[list[str]] = Field(default=UNSET, alias="stringValues")
    """The value or list of values used to scope the dimension. For example, for topic filters, this is the pattern used
    to match the MQTT topic name."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date the dimension was created."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date the dimension was last modified."""


class DescribeDimensionResponseDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    type_: NotRequired[TypeAwsIoTDimensionsApiOrStr]
    string_values: NotRequired[list[str]]
    creation_date: NotRequired[RFC3339DateTime]
    last_modified_date: NotRequired[RFC3339DateTime]
