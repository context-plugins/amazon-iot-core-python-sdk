from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class DimensionsRequest(SdkBaseModel):
    type_: Literal["TOPIC_FILTER"] = Field(default="TOPIC_FILTER", alias="type")
    """Specifies the type of dimension. Supported types: TOPIC_FILTER."""

    string_values: list[str] = Field(alias="stringValues")
    """Specifies the value or list of values for the dimension. For TOPIC_FILTER dimensions, this is a pattern used to
    match the MQTT topic (for example, "admin/#")."""

    tags: Optional[list[TagModel]] = UNSET
    """Metadata that can be used to manage the dimension."""

    client_request_token: str = Field(alias="clientRequestToken")
    """Each dimension must have a unique client request token. If you try to create a new dimension with the same token
    as a dimension that already exists, an exception occurs. If you omit this value, Amazon Web Services SDKs will
    automatically generate a unique client request."""


class DimensionsRequestDict(TypedDict):
    type_: Literal["TOPIC_FILTER"]
    string_values: list[str]
    tags: NotRequired[list[TagModelDict]]
    client_request_token: str
