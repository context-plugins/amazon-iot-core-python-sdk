from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Bucket(SdkBaseModel):
    key_value: Optional[str] = Field(default=UNSET, alias="keyValue")
    """The value counted for the particular bucket."""

    count: Optional[int] = UNSET
    """The number of documents that have the value counted for the particular bucket."""


class BucketDict(TypedDict):
    key_value: NotRequired[str]
    count: NotRequired[int]
